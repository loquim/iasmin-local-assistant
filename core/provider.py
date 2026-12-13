"""Cliente HTTP com suporte a respostas em fluxo do KoboldCpp."""

import json
from collections.abc import Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class ProviderError(RuntimeError):
    """Falha ao comunicar com o modelo local."""


class _ReasoningTagFilter:
    """Remove blocos <think> mesmo quando as tags chegam divididas entre chunks."""

    OPEN_TAG = "<think>"
    CLOSE_TAG = "</think>"

    def __init__(self):
        self._buffer = ""
        self._inside_reasoning = False

    def feed(self, text: str) -> str:
        self._buffer += text
        output: list[str] = []

        while self._buffer:
            lowered = self._buffer.lower()

            if self._inside_reasoning:
                close_at = lowered.find(self.CLOSE_TAG)
                if close_at < 0:
                    keep = len(self.CLOSE_TAG) - 1
                    self._buffer = self._buffer[-keep:] if keep else ""
                    break
                self._buffer = self._buffer[close_at + len(self.CLOSE_TAG):]
                self._inside_reasoning = False
                continue

            open_at = lowered.find(self.OPEN_TAG)
            if open_at >= 0:
                output.append(self._buffer[:open_at])
                self._buffer = self._buffer[open_at + len(self.OPEN_TAG):]
                self._inside_reasoning = True
                continue

            possible_tag = 0
            max_suffix = min(len(self._buffer), len(self.OPEN_TAG) - 1)
            for size in range(max_suffix, 0, -1):
                if lowered.endswith(self.OPEN_TAG[:size]):
                    possible_tag = size
                    break

            safe_length = len(self._buffer) - possible_tag
            if safe_length:
                output.append(self._buffer[:safe_length])
                self._buffer = self._buffer[safe_length:]
            break

        return "".join(output)

    def finish(self) -> str:
        if self._inside_reasoning:
            self._buffer = ""
            return ""
        remaining = self._buffer
        self._buffer = ""
        return remaining


def strip_reasoning_tags(text: str) -> str:
    filter_ = _ReasoningTagFilter()
    return (filter_.feed(text) + filter_.finish()).strip()


class KoboldCppClient:
    def __init__(
        self,
        api_base_url: str,
        model_name: str,
        timeout_seconds: int = 600,
        temperature: float = 0.7,
        max_tokens: int = 700,
    ):
        self.endpoint = api_base_url.rstrip("/") + "/chat/completions"
        self.model_name = model_name
        self.timeout_seconds = timeout_seconds
        self.temperature = temperature
        self.max_tokens = max_tokens

    @staticmethod
    def _extract_text(value) -> str:
        if isinstance(value, str):
            return value
        if isinstance(value, list):
            return "".join(
                str(part.get("text", ""))
                for part in value
                if isinstance(part, dict)
            )
        return ""

    def _payload(
        self,
        messages: list[dict],
        streaming: bool,
        enable_thinking: bool = False,
        max_tokens: int | None = None,
    ) -> dict:
        return {
            "model": self.model_name,
            "messages": messages,
            "temperature": self.temperature,
            "top_p": 0.9,
            "max_tokens": max_tokens if max_tokens is not None else self.max_tokens,
            "stream": streaming,
            "chat_template_kwargs": {"enable_thinking": enable_thinking},
        }

    def _request(self, payload: dict, accept: str):
        request = Request(
            self.endpoint,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Accept": accept,
            },
            method="POST",
        )
        try:
            return urlopen(request, timeout=self.timeout_seconds)
        except HTTPError as exc:
            detail = exc.read(1200).decode("utf-8", errors="replace")
            raise ProviderError(f"KoboldCpp respondeu HTTP {exc.code}: {detail}") from exc
        except URLError as exc:
            reason = getattr(exc, "reason", exc)
            raise ProviderError(
                "Não consegui conectar ao KoboldCpp em "
                f"{self.endpoint}. Confira se o modelo continua aberto. Detalhe: {reason}"
            ) from exc
        except TimeoutError as exc:
            raise ProviderError("O KoboldCpp demorou além do tempo limite para responder.") from exc

    def _chat_complete(
        self,
        messages: list[dict],
        enable_thinking: bool = False,
        max_tokens: int | None = None,
    ) -> str:
        payload = self._payload(
            messages,
            streaming=False,
            enable_thinking=enable_thinking,
            max_tokens=max_tokens,
        )
        with self._request(payload, "application/json") as response:
            raw = response.read()

        try:
            data = json.loads(raw.decode("utf-8"))
            message = data["choices"][0]["message"]
            content = strip_reasoning_tags(self._extract_text(message.get("content", "")))
        except (UnicodeDecodeError, json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
            raise ProviderError("A resposta da API local veio em um formato inesperado.") from exc

        if not content:
            raise ProviderError("O modelo não retornou texto final; conteúdo de raciocínio foi descartado.")
        return content

    def chat(
        self,
        messages: list[dict],
        on_token: Callable[[str], None] | None = None,
        enable_thinking: bool = False,
        max_tokens: int | None = None,
    ) -> str:
        """Gera resposta e envia somente texto final ao callback.

        Campos reasoning_content e blocos <think> nunca são exibidos nem salvos.
        Não inicia uma segunda geração automática quando o SSE termina sem resposta,
        evitando processar o mesmo prompt duas vezes.
        """
        if on_token is None:
            return self._chat_complete(
                messages,
                enable_thinking=enable_thinking,
                max_tokens=max_tokens,
            )

        payload = self._payload(
            messages,
            streaming=True,
            enable_thinking=enable_thinking,
            max_tokens=max_tokens,
        )
        with self._request(payload, "text/event-stream") as response:
            answer = self._read_stream(response, on_token)

        if not answer:
            raise ProviderError(
                "O KoboldCpp encerrou o streaming sem enviar texto final. "
                "Nenhuma segunda geração foi iniciada para evitar duplicar o processamento."
            )
        return answer

    def _read_stream(
        self,
        response,
        on_token: Callable[[str], None],
    ) -> str:
        parts: list[str] = []
        reasoning_filter = _ReasoningTagFilter()

        for raw_line in response:
            line = raw_line.decode("utf-8", errors="replace").strip()
            if not line or line.startswith(":") or not line.startswith("data:"):
                continue

            data = line[5:].strip()
            if data == "[DONE]":
                break
            if not data:
                continue

            try:
                chunk = json.loads(data)
            except json.JSONDecodeError as exc:
                raise ProviderError("O KoboldCpp enviou um bloco SSE inválido.") from exc

            if "error" in chunk:
                raise ProviderError(f"Erro informado pelo KoboldCpp: {chunk['error']}")

            for choice in chunk.get("choices", []):
                delta = choice.get("delta") or {}
                text = self._extract_text(delta.get("content", ""))
                if not text and "message" in choice:
                    text = self._extract_text((choice.get("message") or {}).get("content", ""))
                if not text and "text" in choice:
                    text = self._extract_text(choice.get("text", ""))
                if text:
                    visible = reasoning_filter.feed(text)
                    if visible:
                        parts.append(visible)
                        on_token(visible)

        tail = reasoning_filter.finish()
        if tail:
            parts.append(tail)
            on_token(tail)

        return "".join(parts).strip()
