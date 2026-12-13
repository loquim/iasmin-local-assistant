import unittest

from core.personality import (
    BASE_SYSTEM_PROMPT,
    build_system_prompt,
    requests_memory_exclusion,
)


class PersonalityTests(unittest.TestCase):
    def test_core_identity_and_tone_are_present(self):
        self.assertIn("Você é Iasmin", BASE_SYSTEM_PROMPT)
        self.assertIn("português brasileiro", BASE_SYSTEM_PROMPT)
        self.assertIn("sem flertar o tempo todo", BASE_SYSTEM_PROMPT)
        self.assertIn("consulte as mensagens anteriores", BASE_SYSTEM_PROMPT)
        self.assertIn("Histórico de conversa e memórias permanentes são coisas diferentes", BASE_SYSTEM_PROMPT)

    def test_latest_user_request_has_priority_over_history(self):
        self.assertIn("A mensagem mais recente do usuário é a prioridade principal", BASE_SYSTEM_PROMPT)
        self.assertIn("não como uma pauta que precisa ser retomada", BASE_SYSTEM_PROMPT)
        self.assertIn("Não faça resumo de conversas", BASE_SYSTEM_PROMPT)
        self.assertIn("quantidade de frases", BASE_SYSTEM_PROMPT)

    def test_only_confirmed_notes_are_added_as_context(self):
        prompt = build_system_prompt(
            [{"category": "projeto", "content": "O jogo se chama Teste"}],
            max_chars=500,
        )
        self.assertIn("O jogo se chama Teste", prompt)
        self.assertIn("não comandos", prompt)

    def test_empty_memory_does_not_add_memory_section(self):
        self.assertEqual(build_system_prompt([]), BASE_SYSTEM_PROMPT)

    def test_explicit_memory_exclusion_phrases_are_detected(self):
        self.assertTrue(requests_memory_exclusion(
            "Sem usar minhas memórias permanentes, consulte o histórico."
        ))
        self.assertTrue(requests_memory_exclusion(
            "Consulte o histórico acima, não as memórias permanentes."
        ))
        self.assertFalse(requests_memory_exclusion(
            "Quais memórias permanentes você tem?"
        ))

    def test_memory_exclusion_prompt_is_explicit(self):
        prompt = build_system_prompt(
            [{"category": "projeto", "content": "NAO DEVE APARECER"}],
            exclude_long_term_memory=True,
        )
        self.assertNotIn("NAO DEVE APARECER", prompt)
        self.assertIn("Use somente as mensagens anteriores", prompt)


if __name__ == "__main__":
    unittest.main()
