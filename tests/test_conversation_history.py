import tempfile
import unittest
from pathlib import Path

from core.assistant import IasminAssistant
from core.config import load_config


class FakeProvider:
    def __init__(self, answer):
        self.answer = answer
        self.messages = None

    def chat(self, messages, on_token=None):
        self.messages = messages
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

        # Simula fechar e reabrir a aplicação, mantendo o mesmo banco SQLite.
        second_run = IasminAssistant(self.config)
        second_provider = FakeProvider("Você mencionou Eco-Terraform.")
        second_run.provider = second_provider
        second_run.respond("Qual é o nome do meu projeto?")

        self.assertIsNotNone(second_provider.messages)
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

    def test_new_conversation_does_not_reuse_old_messages(self):
        assistant = IasminAssistant(self.config)
        first_provider = FakeProvider("Resposta antiga.")
        assistant.provider = first_provider
        assistant.respond("Mensagem da conversa antiga.")
        assistant.new_conversation()

        second_provider = FakeProvider("Resposta nova.")
        assistant.provider = second_provider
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
