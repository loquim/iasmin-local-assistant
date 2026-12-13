"""Orquestra conversa, personalidade, memória e modelo local."""

from collections.abc import Callable

from .config import AppConfig
from .memory import MemoryStore
from .personality import (
    LIGHT_CONTEXT_PROMPT,
    MICRO_CONVERSATION_PROMPT,
    QUICK_CONVERSATION_PROMPT,
    build_system_prompt,
    is_lightweight_casual_message,
    is_lightweight_contextual_turn,
    is_micro_casual_message,
    is_short_conversational_turn,
    is_standalone_simple_code_request,
    requests_deep_reasoning,
    requests_memory_exclusion,
)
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
        micro_mode = is_micro_casual_message(user_text)
        simple_code_mode = is_standalone_simple_code_request(user_text)
        quick_mode = is_lightweight_casual_message(user_text) or simple_code_mode
        enable_thinking = requests_deep_reasoning(user_text)
        request_max_tokens = None

        if quick_mode:
            # Papo breve não precisa carregar memórias nem histórico antigo.
            prompt = MICRO_CONVERSATION_PROMPT if micro_mode else QUICK_CONVERSATION_PROMPT
            messages = [
                {"role": "system", "content": prompt},
                {"role": "user", "content": user_text},
            ]
            enable_thinking = False
            if micro_mode:
                # Saudações simples continuam com um teto muito baixo.
                request_max_tokens = 24
            elif not simple_code_mode:
                # Conversa casual não precisa de uma resposta de vários parágrafos.
                request_max_tokens = 96
        elif (
            not enable_thinking
            and not requests_memory_exclusion(user_text)
            and is_lightweight_contextual_turn(user_text)
        ):
            # Conversa comum: instrução mínima, sem memórias permanentes e com
            # apenas quatro trocas recentes para preservar o assunto em andamento.
            history = self.memory.recent_messages(
                self.conversation_id,
                limit=min(self.config.history_messages, 8),
            )
            messages = [{"role": "system", "content": LIGHT_CONTEXT_PROMPT}]
            for item in history:
                content = item["content"]
                if item["role"] == "assistant":
                    content = strip_reasoning_tags(content)
                    if not content:
                        continue
                messages.append({"role": item["role"], "content": content})
            # Conversas com histórico precisam de margem para concluir a ideia
            # sem transformar cada turno em uma resposta longa.
            request_max_tokens = 128
        else:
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
                compact=not enable_thinking,
            )
            if (
                not enable_thinking
                and not exclude_long_term_memory
                and is_short_conversational_turn(user_text)
            ):
                # Mantém a conversa ágil sem limitar pedidos técnicos/detalhados.
                request_max_tokens = 128

            history = self.memory.recent_messages(
                self.conversation_id,
                limit=self.config.history_messages,
            )
            messages = [{"role": "system", "content": system_prompt}]
            for item in history:
                content = item["content"]
                if item["role"] == "assistant":
                    content = strip_reasoning_tags(content)
                    if not content:
                        continue
                messages.append({"role": item["role"], "content": content})

        provider_options = {
            "on_token": on_token,
            "enable_thinking": enable_thinking,
        }
        if enable_thinking:
            # O orçamento precisa comportar raciocínio interno e resposta final.
            # O piso só vale para tarefas profundas; conversas comuns preservam
            # seus limites curtos e o valor configurado continua podendo ser maior.
            provider_options["max_tokens"] = max(self.config.max_tokens, 2048)
        elif request_max_tokens is not None:
            provider_options["max_tokens"] = request_max_tokens

        answer = self.provider.chat(messages, **provider_options)
        self.memory.add_message(self.conversation_id, "assistant", answer)
        return answer
