import tempfile
import unittest
from pathlib import Path

from core.assistant import IasminAssistant
from core.config import load_config


class FakeProvider:
    def __init__(self, answer):
        self.answer = answer
        self.messages = None
        self.requests = []

    def chat(self, messages, on_token=None, enable_thinking=False, max_tokens=None):
        self.messages = messages
        self.enable_thinking = enable_thinking
        self.max_tokens = max_tokens
        self.requests.append({
            "enable_thinking": enable_thinking,
            "max_tokens": max_tokens,
        })
        return self.answer


class ConversationHistoryTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.config = load_config(self.root)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_previous_session_history_is_sent_to_model(self):
        first_run = IasminAssistant(self.config)
        first_provider = FakeProvider("Você mencionou Eco-Terraform.")
        first_run.provider = first_provider
        first_run.respond("Meu projeto se chama Eco-Terraform.")

        second_run = IasminAssistant(self.config)
        second_provider = FakeProvider("Você mencionou Eco-Terraform.")
        second_run.provider = second_provider
        second_run.respond("Qual é o nome do meu projeto?")

        user_history = [
            item["content"]
            for item in second_provider.messages
            if item["role"] == "user"
        ]
        assistant_history = [
            item["content"]
            for item in second_provider.messages
            if item["role"] == "assistant"
        ]
        self.assertIn("Meu projeto se chama Eco-Terraform.", user_history)
        self.assertIn("Você mencionou Eco-Terraform.", assistant_history)
        self.assertIn("Qual é o nome do meu projeto?", user_history)

    def test_model_context_is_limited_to_configured_recent_window(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Histórico recente mantido.")
        assistant.provider = provider

        for index in range(20):
            assistant.memory.add_message(
                assistant.conversation_id,
                "user",
                f"Mensagem antiga do usuário {index}.",
            )
            assistant.memory.add_message(
                assistant.conversation_id,
                "assistant",
                f"Resposta antiga da Iasmin {index}.",
            )

        assistant.respond("Explique detalhadamente o histórico desta conversa e identifique o padrão.")
        context = [
            item for item in provider.messages
            if item["role"] != "system"
        ]
        contents = [item["content"] for item in context]

        self.assertEqual(len(context), self.config.history_messages)
        self.assertNotIn("Mensagem antiga do usuário 0.", contents)
        self.assertIn("Explique detalhadamente o histórico desta conversa e identifique o padrão.", contents)

    def test_legacy_think_blocks_are_removed_from_model_history(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Resposta nova.")
        assistant.provider = provider

        assistant.memory.add_message(assistant.conversation_id, "user", "Pergunta antiga.")
        assistant.memory.add_message(
            assistant.conversation_id,
            "assistant",
            "<think>raciocínio privado antigo</think>Resposta final antiga.",
        )
        assistant.memory.add_message(
            assistant.conversation_id,
            "assistant",
            "<think>bloco interno antigo sem fechamento",
        )

        assistant.respond("Esta é a pergunta atual.")
        contents = [item["content"] for item in provider.messages]
        combined = "\n".join(contents)

        self.assertIn("Resposta final antiga.", contents)
        self.assertNotIn("raciocínio privado antigo", combined)
        self.assertNotIn("bloco interno antigo sem fechamento", combined)
        self.assertIn("Esta é a pergunta atual.", contents)

    def test_casual_greeting_uses_compact_prompt_without_history_or_memory(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Oi! Tudo bem por aqui.")
        assistant.provider = provider
        assistant.memory.add_memory("MEMORIA_DE_PROJETO_QUE_NAO_E_RELEVANTE", category="projeto")
        assistant.memory.add_message(
            assistant.conversation_id, "user", "Na conversa anterior falamos de um projeto longo."
        )
        assistant.memory.add_message(
            assistant.conversation_id, "assistant", "Resposta antiga sobre o projeto."
        )

        assistant.respond("Oi, Iasmin! Tudo bem?")

        self.assertEqual(len(provider.messages), 2)
        self.assertEqual(provider.messages[0]["role"], "system")
        self.assertIn("Você é Iasmin", provider.messages[0]["content"])
        self.assertIn("natural, calorosa e espontânea", provider.messages[0]["content"])
        self.assertNotIn("seis palavras", provider.messages[0]["content"])
        self.assertNotIn("MEMORIA_DE_PROJETO_QUE_NAO_E_RELEVANTE", provider.messages[0]["content"])
        self.assertEqual(provider.messages[1], {"role": "user", "content": "Oi, Iasmin! Tudo bem?"})
        self.assertFalse(provider.enable_thinking)
        self.assertEqual(provider.max_tokens, 24)

    def test_open_ended_casual_request_keeps_regular_quick_prompt(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Uma curiosidade breve.")
        assistant.provider = provider

        assistant.respond("Me conte uma curiosidade interessante.")

        self.assertEqual(len(provider.messages), 2)
        self.assertIn("priorize o pedido atual", provider.messages[0]["content"])
        self.assertNotIn("seis palavras", provider.messages[0]["content"])
        self.assertEqual(provider.max_tokens, 96)
        self.assertFalse(provider.enable_thinking)

    def test_game_invitation_uses_quick_prompt_then_next_turn_keeps_history(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Bora! Você prefere aventura ou estratégia?")
        assistant.provider = provider
        assistant.memory.add_memory(
            "NOTA_ANTIGA_QUE_NAO_E_RELEVANTE_AO_CONVITE", category="projeto"
        )
        # Existe uma conversa arquivada, mas a nova atividade começa sem herdá-la.
        assistant.memory.add_message(
            assistant.conversation_id, "user", "Antes conversamos sobre programação."
        )
        assistant.memory.add_message(
            assistant.conversation_id, "assistant", "A conversa anterior era sobre código."
        )
        assistant.new_conversation()

        assistant.respond("Oi, Iasmin! Bora jogar alguma coisa hoje?")
        first_messages = list(provider.messages)
        self.assertEqual(len(first_messages), 2)
        self.assertIn("priorize o pedido atual", first_messages[0]["content"])
        self.assertNotIn("HISTÓRICO", first_messages[0]["content"])
        self.assertNotIn("NOTA_ANTIGA_QUE_NAO_E_RELEVANTE_AO_CONVITE", first_messages[0]["content"])
        self.assertFalse(provider.enable_thinking)
        self.assertEqual(provider.max_tokens, 96)

        assistant.respond(
            "Encontrei um chefe muito difícil. Ele levantou um escudo e começou a carregar um ataque."
        )
        second_contents = [item["content"] for item in provider.messages]
        self.assertIn("Encontrei um chefe muito difícil. Ele levantou um escudo e começou a carregar um ataque.", second_contents)
        self.assertIn("Oi, Iasmin! Bora jogar alguma coisa hoje?", second_contents)
        self.assertTrue(any("Você prefere aventura ou estratégia?" in item for item in second_contents))
        self.assertIn("histórico recente", provider.messages[0]["content"])
        self.assertNotIn("NOTA_ANTIGA_QUE_NAO_E_RELEVANTE_AO_CONVITE", "\n".join(second_contents))
        self.assertLess(len(provider.messages[0]["content"]), 1200)
        self.assertFalse(provider.enable_thinking)
        self.assertEqual(provider.max_tokens, 128)

    def test_game_context_prompt_labels_weaknesses_as_hypotheses(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Não dá para concluir uma fraqueza só pela resistência.")
        assistant.provider = provider
        assistant.memory.add_memory(
            "MEMORIA_PERMANENTE_NAO_ENVIAR", category="geral"
        )
        assistant.memory.add_message(
            assistant.conversation_id, "user",
            "O chefe levanta um escudo e prepara um ataque."
        )
        assistant.memory.add_message(
            assistant.conversation_id, "assistant",
            "Pode ser um padrão defensivo, mas ainda não sabemos como funciona."
        )

        assistant.respond("Ele também resiste a fogo. Gelo é a fraqueza dele?")

        prompt = provider.messages[0]["content"]
        self.assertIn("Em jogos, trate convenções do gênero", prompt)
        self.assertIn("como hipóteses", prompt)
        self.assertIn("considere custo e risco", prompt)
        self.assertIn("Ideias arriscadas devem ser condicionais", prompt)
        self.assertNotIn("MEMORIA_PERMANENTE_NAO_ENVIAR", prompt)
        self.assertFalse(provider.enable_thinking)
        self.assertEqual(provider.max_tokens, 128)

    def test_serious_real_world_question_uses_full_contextual_prompt(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Dor no peito pode exigir atendimento urgente.")
        assistant.provider = provider

        assistant.respond("Estou com dor no peito, o que devo fazer?")

        prompt = provider.messages[0]["content"]
        self.assertIn("Em saúde, segurança, direito e finanças pessoais", prompt)
        self.assertIn("não chute; reconheça limites", prompt)
        self.assertNotIn("Em jogos, separe fatos de hipóteses", prompt)
        self.assertFalse(provider.enable_thinking)
        self.assertIsNone(provider.max_tokens)

    def test_short_contextual_follow_up_keeps_game_history(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Ele ficou vulnerável depois de perder o escudo.")
        assistant.provider = provider
        assistant.memory.add_message(
            assistant.conversation_id, "user",
            "O chefe levantou o escudo e começou a carregar um ataque."
        )
        assistant.memory.add_message(
            assistant.conversation_id, "assistant",
            "Parece que ele vai atacar assim que terminar de carregar."
        )

        assistant.respond("Por que ele fez isso?")

        contents = [item["content"] for item in provider.messages]
        self.assertGreater(len(provider.messages), 2)
        self.assertIn(
            "O chefe levantou o escudo e começou a carregar um ataque.",
            contents,
        )
        self.assertIn("Por que ele fez isso?", contents)
        self.assertIn("histórico recente", provider.messages[0]["content"])
        self.assertLess(len(provider.messages[0]["content"]), 1200)
        self.assertFalse(provider.enable_thinking)
        self.assertEqual(provider.max_tokens, 128)

    def test_ordinary_chat_uses_minimal_prompt_recent_history_and_no_saved_memories(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Entendi. Quer me contar mais?")
        assistant.provider = provider
        assistant.memory.add_memory(
            "MEMORIA_ANTIGA_NAO_RELEVANTE", category="geral"
        )
        for index in range(12):
            assistant.memory.add_message(
                assistant.conversation_id, "user", f"Mensagem antiga {index}."
            )
            assistant.memory.add_message(
                assistant.conversation_id, "assistant", f"Resposta antiga {index}."
            )

        assistant.respond("Hoje foi um dia complicado, acredita?")

        prompt = provider.messages[0]["content"]
        history = provider.messages[1:]
        self.assertLess(len(prompt), 1200)
        self.assertIn("histórico recente", prompt)
        self.assertNotIn("MEMORIA_ANTIGA_NAO_RELEVANTE", prompt)
        self.assertEqual(len(history), 8)
        self.assertIn("Mensagem antiga 11.", [item["content"] for item in history])
        self.assertIn("Hoje foi um dia complicado, acredita?", [item["content"] for item in history])
        self.assertFalse(provider.enable_thinking)
        self.assertEqual(provider.max_tokens, 128)

    def test_technical_request_enables_thinking_and_keeps_context(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Vamos analisar o código.")
        assistant.provider = provider
        assistant.memory.add_message(
            assistant.conversation_id, "user", "Estamos trabalhando em um pequeno projeto."
        )
        assistant.memory.add_message(
            assistant.conversation_id, "assistant", "Certo, vou manter o contexto do projeto."
        )
        assistant.respond(
            "Analise a arquitetura do sistema, encontre a causa desse bug e proponha uma correção robusta."
        )

        self.assertTrue(provider.enable_thinking)
        self.assertEqual(provider.max_tokens, 2048)
        self.assertGreater(len(provider.messages), 2)
        self.assertIn("Estamos trabalhando em um pequeno projeto.", "\n".join(
            item["content"] for item in provider.messages
        ))
        self.assertIn("HISTÓRICO", provider.messages[0]["content"])

    def test_thinking_is_disabled_again_after_a_technical_request(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Resposta de teste.")
        assistant.provider = provider

        assistant.respond(
            "Analise a arquitetura do sistema, encontre a causa desse bug e proponha uma correção."
        )
        self.assertTrue(provider.requests[-1]["enable_thinking"])
        self.assertEqual(provider.requests[-1]["max_tokens"], 2048)

        assistant.respond("Explique em termos simples como funciona a memória RAM.")
        self.assertFalse(provider.requests[-1]["enable_thinking"])

        assistant.respond("Oi, Iasmin!")
        self.assertFalse(provider.requests[-1]["enable_thinking"])

        self.assertEqual(
            [request["enable_thinking"] for request in provider.requests],
            [True, False, False],
        )

    def test_simple_code_generation_uses_compact_prompt_without_thinking(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("Segue a função.")
        assistant.provider = provider

        assistant.respond(
            "Crie uma função em Python chamada contar_vogais(texto) que conte as vogais."
        )

        self.assertFalse(provider.enable_thinking)
        self.assertEqual(len(provider.messages), 2)
        self.assertIn("priorize o pedido atual", provider.messages[0]["content"])
        self.assertNotIn("HISTÓRICO", provider.messages[0]["content"])
        self.assertEqual(
            provider.messages[1]["content"],
            "Crie uma função em Python chamada contar_vogais(texto) que conte as vogais.",
        )
        self.assertIsNone(provider.max_tokens)

    def test_standalone_general_question_uses_compact_prompt(self):
        assistant = IasminAssistant(self.config)
        provider = FakeProvider("A luz azul se espalha mais pela atmosfera.")
        assistant.provider = provider
        assistant.memory.add_message(
            assistant.conversation_id, "user", "Falamos antes sobre um projeto longo."
        )

        assistant.respond(
            "Por que o céu parece azul durante o dia? Explique de forma simples."
        )

        self.assertFalse(provider.enable_thinking)
        self.assertEqual(len(provider.messages), 2)
        self.assertIn("priorize o pedido atual", provider.messages[0]["content"])
        self.assertIn("não retome temas antigos sem ligação", provider.messages[0]["content"])
        self.assertEqual(
            provider.messages[1]["content"],
            "Por que o céu parece azul durante o dia? Explique de forma simples.",
        )

    def test_new_conversation_does_not_reuse_old_messages(self):
        assistant = IasminAssistant(self.config)
        first_provider = FakeProvider("Resposta antiga.")
        assistant.provider = first_provider
        assistant.respond("Mensagem da conversa antiga.")
        assistant.new_conversation()

        second_provider = FakeProvider("Resposta nova.")
        assistant.provider = second_provider
        second_provider.messages = None
        assistant.respond("Mensagem da conversa nova.")

        user_history = [
            item["content"]
            for item in second_provider.messages
            if item["role"] == "user"
        ]
        self.assertNotIn("Mensagem da conversa antiga.", user_history)
        self.assertIn("Mensagem da conversa nova.", user_history)


if __name__ == "__main__":
    unittest.main()
