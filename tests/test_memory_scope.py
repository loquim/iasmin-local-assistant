import tempfile
import unittest
from pathlib import Path

from core.assistant import IasminAssistant
from core.config import load_config


class CaptureProvider:
    def __init__(self):
        self.messages = None

    def chat(self, messages, on_token=None, enable_thinking=False, max_tokens=None):
        self.messages = messages
        self.enable_thinking = enable_thinking
        self.max_tokens = max_tokens
        return "Vou responder somente com base no histórico."


class MemoryScopeTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.config = load_config(Path(self.temp_dir.name))
        self.assistant = IasminAssistant(self.config)
        self.provider = CaptureProvider()
        self.assistant.provider = self.provider

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_memory_store_is_omitted_but_conversation_history_is_kept(self):
        self.assistant.memory.add_memory(
            "MARCADOR_MEMORIA_SECRETA_4821",
            category="projeto",
        )
        self.assistant.memory.add_message(
            self.assistant.conversation_id,
            "user",
            "Na conversa anterior eu perguntei sobre arquitetura de jogo 2D.",
        )
        self.assistant.memory.add_message(
            self.assistant.conversation_id,
            "assistant",
            "Conversamos sobre separar lógica, apresentação e dados.",
        )

        self.assistant.respond(
            "Sem usar minhas memórias permanentes, o que eu perguntei antes?"
        )

        system_message = self.provider.messages[0]["content"]
        all_content = "\n".join(item["content"] for item in self.provider.messages)

        self.assertNotIn("MARCADOR_MEMORIA_SECRETA_4821", all_content)
        self.assertIn("MODO DESTA RESPOSTA — HISTÓRICO SEM MEMÓRIA PERMANENTE", system_message)
        self.assertIn("arquitetura de jogo 2D", all_content)
        self.assertIn("separar lógica, apresentação e dados", all_content)
        self.assertIsNone(self.provider.max_tokens)

    def test_normal_request_still_receives_saved_memory(self):
        self.assistant.memory.add_memory(
            "MARCADOR_MEMORIA_NORMAL_9027",
            category="projeto",
        )

        self.assistant.respond("Sobre o que estamos trabalhando?")

        all_content = "\n".join(item["content"] for item in self.provider.messages)
        self.assertIn("MARCADOR_MEMORIA_NORMAL_9027", all_content)
        self.assertNotIn("HISTÓRICO SEM MEMÓRIA PERMANENTE", all_content)


if __name__ == "__main__":
    unittest.main()
