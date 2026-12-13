"""Carregamento e validação da configuração local da Iasmin."""

from dataclasses import dataclass
import json
from pathlib import Path
from urllib.parse import urlparse


class ConfigError(ValueError):
    """Configuração inválida ou insegura."""


@dataclass(frozen=True)
class AppConfig:
    root_dir: Path
    api_base_url: str
    model_name: str
    timeout_seconds: int
    temperature: float
    max_tokens: int
    history_messages: int
    memory_context_chars: int
    database_path: Path


def load_config(root_dir: Path | None = None) -> AppConfig:
    root = (root_dir or Path(__file__).resolve().parents[1]).resolve()
    local_file = root / "config" / "iasmin.local.json"

    values = {
        "api_base_url": "http://127.0.0.1:5001/v1",
        "model_name": "local-model",
        "timeout_seconds": 600,
        "temperature": 0.7,
        "max_tokens": 700,
        "history_messages": 12,
        "memory_context_chars": 3500,
        "database_path": "data/memory/iasmin.sqlite3",
    }

    if local_file.exists():
        try:
            user_values = json.loads(local_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ConfigError(f"Não consegui ler {local_file}: {exc}") from exc
        if not isinstance(user_values, dict):
            raise ConfigError("iasmin.local.json precisa conter um objeto JSON.")
        unknown = set(user_values) - set(values)
        if unknown:
            raise ConfigError("Configurações desconhecidas: " + ", ".join(sorted(unknown)))
        values.update(user_values)

    parsed = urlparse(str(values["api_base_url"]).rstrip("/"))
    if parsed.scheme != "http" or parsed.hostname not in {"127.0.0.1", "localhost", "::1"}:
        raise ConfigError("A API deve apontar para localhost por segurança.")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ConfigError("A URL da API não pode conter credenciais, query ou fragmento.")
    api_base_url = str(values["api_base_url"]).rstrip("/")
    if not parsed.path.endswith("/v1"):
        raise ConfigError("A URL da API deve terminar em /v1 (ex.: http://127.0.0.1:5001/v1).")

    def bounded_int(name: str, minimum: int, maximum: int) -> int:
        value = values[name]
        if isinstance(value, bool) or not isinstance(value, int) or not minimum <= value <= maximum:
            raise ConfigError(f"{name} precisa ser um número inteiro entre {minimum} e {maximum}.")
        return value

    timeout_seconds = bounded_int("timeout_seconds", 30, 1800)
    max_tokens = bounded_int("max_tokens", 64, 2048)
    history_messages = bounded_int("history_messages", 2, 30)
    memory_context_chars = bounded_int("memory_context_chars", 200, 6000)

    try:
        temperature = float(values["temperature"])
    except (TypeError, ValueError) as exc:
        raise ConfigError("temperature precisa ser um número entre 0 e 2.") from exc
    if not 0.0 <= temperature <= 2.0:
        raise ConfigError("temperature precisa ficar entre 0 e 2.")

    model_name = values["model_name"]
    if not isinstance(model_name, str) or not model_name.strip():
        raise ConfigError("model_name não pode ficar vazio.")

    database_path = (root / str(values["database_path"])).resolve()
    if not database_path.is_relative_to(root):
        raise ConfigError("database_path precisa ficar dentro da pasta da Iasmin.")

    return AppConfig(
        root_dir=root,
        api_base_url=api_base_url,
        model_name=model_name.strip(),
        timeout_seconds=timeout_seconds,
        temperature=temperature,
        max_tokens=max_tokens,
        history_messages=history_messages,
        memory_context_chars=memory_context_chars,
        database_path=database_path,
    )
