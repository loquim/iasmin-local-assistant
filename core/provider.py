"""Cliente mínimo para a API OpenAI-compatível do KoboldCpp."""

import json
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

    def chat(self, messages: list[dict]) -> str:
        payload = {
            "model": self.model_name,
            "messages": messages,
            "temperature": self.temperature,
            "top_p": 0.9,
            "max_tokens": self.max_tokens,
            "stream": False,
        }
        request = Request(
            self.endpoint,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )

        try:
            with urlopen(request, timeout=self.timeout_seconds) as response:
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
            content = message.get("content", "")
            if isinstance(content, list):
                content = "".join(
                    part.get("text", "") for part in content if isinstance(part, dict)
                )
            content = str(content).strip()
        except (UnicodeDecodeError, json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
            raise ProviderError("A resposta da API local veio em um formato inesperado.") from exc

        if not content:
            raise ProviderError("O modelo retornou uma resposta vazia.")
        return content
