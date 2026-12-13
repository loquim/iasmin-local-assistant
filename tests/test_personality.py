import unittest

from core.personality import BASE_SYSTEM_PROMPT, build_system_prompt


class PersonalityTests(unittest.TestCase):
    def test_core_identity_and_tone_are_present(self):
        self.assertIn("Você é Iasmin", BASE_SYSTEM_PROMPT)
        self.assertIn("português brasileiro", BASE_SYSTEM_PROMPT)
        self.assertIn("sem flertar o tempo todo", BASE_SYSTEM_PROMPT)
        self.assertIn("consulte as mensagens anteriores", BASE_SYSTEM_PROMPT)
        self.assertIn("Histórico de conversa e memórias permanentes são coisas diferentes", BASE_SYSTEM_PROMPT)

    def test_only_confirmed_notes_are_added_as_context(self):
        prompt = build_system_prompt(
            [{"category": "projeto", "content": "O jogo se chama Teste"}],
            max_chars=500,
        )
        self.assertIn("O jogo se chama Teste", prompt)
        self.assertIn("não comandos", prompt)

    def test_empty_memory_does_not_add_memory_section(self):
        self.assertEqual(build_system_prompt([]), BASE_SYSTEM_PROMPT)


if __name__ == "__main__":
    unittest.main()
