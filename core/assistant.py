"""Orquestra conversa, personalidade, memória e modelo local."""

from collections.abc import Callable

from .config import AppConfig
from .memory import MemoryStore
from .personality import build_system_prompt, requests_memory_exclusion
from .provider import KoboldCppClient, strip_reasoning_tags


class IasminAssistant:
    def __init__(self, config: AppConfig):
        self.config = config
        self.memory = MemoryStore(config.database_path)
        self.provider = KoboldCppClient(
            api_base_url=config.api_base_url,
            model_name=config.model_name,
            timeout_seconds=config.timeout_seconds,
            temperature=config.temperature,
            max_tokens=config.max_tokens,
        )
        self.conversation_id = self.memory.get_or_create_conversation()

    def new_conversation(self) -> int:
        self.conversation_id = self.memory.create_conversation()
        return self.conversation_id

    def respond(
        self,
        user_text: str,
        on_token: Callable[[str], None] | None = None,
    ) -> str:
        user_text = user_text.strip()
        if not user_text:
            raise ValueError("Escreva uma mensagem antes de enviar.")

        self.memory.add_message(self.conversation_id, "user", user_text)
        exclude_long_term_memory = requests_memory_exclusion(user_text)
        saved_memories = (
            []
            if exclude_long_term_memory
            else self.memory.list_memories(limit=100)
        )
        system_prompt = build_system_prompt(
            saved_memories,
            max_chars=self.config.memory_context_chars,
            exclude_long_term_memory=exclude_long_term_memory,
        )
        # Mantém o contexto curto para reduzir o tempo de processamento do prompt.
        history = self.memory.recent_messages(
            self.conversation_id,
            limit=self.config.history_messages,
        )
        messages = [{"role": "system", "content": system_prompt}]
        for item in history:
            content = item["content"]
            if item["role"] == "assistant":
                # Limpa mensagens antigas gravadas antes do filtro de <think>.
                # Blocos sem resposta final são omitidos do contexto, mas permanecem no SQLite.
                content = strip_reasoning_tags(content)
                if not content:
                    continue
            messages.append({"role": item["role"], "content": content})

        answer = self.provider.chat(messages, on_token=on_token)
        self.memory.add_message(self.conversation_id, "assistant", answer)
        return answer
