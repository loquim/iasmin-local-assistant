import tempfile
import unittest
from pathlib import Path

from core.memory import MemoryStore


class MemoryStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = Path(self.temp_dir.name) / "iasmin.sqlite3"
        self.store = MemoryStore(self.database)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_conversation_messages_persist_and_keep_order(self):
        conversation_id = self.store.create_conversation("Teste")
        self.store.add_message(conversation_id, "user", "Olá")
        self.store.add_message(conversation_id, "assistant", "Oi!")
        messages = self.store.recent_messages(conversation_id, limit=10)
        self.assertEqual([item["role"] for item in messages], ["user", "assistant"])
        self.assertEqual([item["content"] for item in messages], ["Olá", "Oi!"])

        reopened = MemoryStore(self.database)
        self.assertEqual(len(reopened.recent_messages(conversation_id)), 2)

    def test_memory_can_be_created_listed_edited_and_deleted(self):
        memory_id = self.store.add_memory("Prefere português brasileiro", "preferencia")
        self.assertEqual(self.store.list_memories()[0]["content"], "Prefere português brasileiro")
        self.assertTrue(self.store.update_memory(memory_id, "Prefere respostas em português brasileiro"))
        self.assertEqual(self.store.list_memories()[0]["content"], "Prefere respostas em português brasileiro")
        self.assertTrue(self.store.delete_memory(memory_id))
        self.assertEqual(self.store.list_memories(), [])

    def test_invalid_category_is_rejected(self):
        with self.assertRaises(ValueError):
            self.store.add_memory("Texto", "categoria-inexistente")

    def test_empty_memory_is_rejected(self):
        with self.assertRaises(ValueError):
            self.store.add_memory("   ")


if __name__ == "__main__":
    unittest.main()
