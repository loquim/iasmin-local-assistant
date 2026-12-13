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

    def _payload(self, messages: list[dict], streaming: bool) -> dict:
        return {
            "model": self.model_name,
            "messages": messages,
            "temperature": self.temperature,
            "top_p": 0.9,
            "max_tokens": self.max_tokens,
            "stream": streaming,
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

    def _chat_complete(self, messages: list[dict]) -> str:
        payload = self._payload(messages, streaming=False)
        with self._request(payload, "application/json") as response:
            raw = response.read()

        try:
            data = json.loads(raw.decode("utf-8"))
            message = data["choices"][0]["message"]
            content = self._extract_text(message.get("content", "")).strip()
        except (UnicodeDecodeError, json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
            raise ProviderError("A resposta da API local veio em um formato inesperado.") from exc

        if not content:
            raise ProviderError("O modelo retornou uma resposta vazia.")
        return content

    def chat(
        self,
        messages: list[dict],
        on_token: Callable[[str], None] | None = None,
    ) -> str:
        """Gera resposta e, quando informado, envia cada bloco final ao callback.

        Raciocínio interno enviado separadamente como reasoning_content nunca é exibido.
        Se o servidor terminar o SSE sem enviar texto final, uma chamada normal é usada
        como fallback para que o usuário ainda receba a resposta.
        """
        if on_token is None:
            return self._chat_complete(messages)

        payload = self._payload(messages, streaming=True)
        with self._request(payload, "text/event-stream") as response:
            answer = self._read_stream(response, on_token)

        if answer:
            return answer

        # Alguns modelos enviam reasoning_content separado e podem não emitir
        # delta.content no fluxo. Não exibimos o raciocínio; tentamos obter a
        # resposta final pela rota não-streaming em vez de falhar silenciosamente.
        answer = self._chat_complete(messages)
        on_token(answer)
        return answer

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
                # reasoning_content é separado do texto final nos modelos de raciocínio.
                # Ele não deve ser exibido como resposta ao usuário.
                text = self._extract_text(delta.get("content", ""))
                if not text and "message" in choice:
                    text = self._extract_text((choice.get("message") or {}).get("content", ""))
                if not text and "text" in choice:
                    text = self._extract_text(choice.get("text", ""))
                if text:
                    parts.append(text)
                    on_token(text)

        return "".join(parts).strip()
