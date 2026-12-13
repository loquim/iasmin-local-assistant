"""Cliente HTTP com suporte a respostas em fluxo do KoboldCpp."""

import json
from collections.abc import Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class ProviderError(RuntimeError):
    """Falha ao comunicar com o modelo local."""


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

    def chat(
        self,
        messages: list[dict],
        on_token: Callable[[str], None] | None = None,
    ) -> str:
        """Gera resposta e, quando informado, envia cada bloco ao callback.

        O callback ativa SSE (stream=true). Sem callback, mantém o modo
        tradicional de resposta completa para compatibilidade com testes e uso externo.
        """
        streaming = on_token is not None
        payload = {
            "model": self.model_name,
            "messages": messages,
            "temperature": self.temperature,
            "top_p": 0.9,
            "max_tokens": self.max_tokens,
            "stream": streaming,
        }
        request = Request(
            self.endpoint,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Accept": "text/event-stream" if streaming else "application/json",
            },
            method="POST",
        )

        try:
            with urlopen(request, timeout=self.timeout_seconds) as response:
                if streaming:
                    return self._read_stream(response, on_token)
                raw = response.read()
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

        try:
            data = json.loads(raw.decode("utf-8"))
            message = data["choices"][0]["message"]
            content = self._extract_text(message.get("content", "")).strip()
        except (UnicodeDecodeError, json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
            raise ProviderError("A resposta da API local veio em um formato inesperado.") from exc

        if not content:
            raise ProviderError("O modelo retornou uma resposta vazia.")
        return content

    def _read_stream(
        self,
        response,
        on_token: Callable[[str], None],
    ) -> str:
        parts: list[str] = []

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
                if text:
                    parts.append(text)
                    on_token(text)

        answer = "".join(parts).strip()
        if not answer:
            raise ProviderError("O fluxo terminou sem texto de resposta.")
        return answer
