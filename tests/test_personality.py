import unittest

from core.personality import (
    BASE_SYSTEM_PROMPT,
    build_system_prompt,
    requests_memory_exclusion,
    is_lightweight_casual_message,
    is_lightweight_contextual_turn,
    requests_deep_reasoning,
    QUICK_CONVERSATION_PROMPT,
    MICRO_CONVERSATION_PROMPT,
    CONTEXTUAL_CONVERSATION_PROMPT,
    LIGHT_CONTEXT_PROMPT,
    is_micro_casual_message,
    is_short_conversational_turn,
    is_standalone_simple_code_request,
)


class PersonalityTests(unittest.TestCase):
    def test_core_identity_and_tone_are_present(self):
        self.assertIn("Você é Iasmin", BASE_SYSTEM_PROMPT)
        self.assertIn("mulher adulta jovem (18+)", BASE_SYSTEM_PROMPT)
        self.assertIn("namorada do usuário", BASE_SYSTEM_PROMPT)
        self.assertIn("não transforme assuntos técnicos ou sérios em romance", BASE_SYSTEM_PROMPT)
        self.assertIn("português brasileiro", BASE_SYSTEM_PROMPT)
        self.assertIn("sem flertar o tempo todo", BASE_SYSTEM_PROMPT)
        self.assertIn("IDENTIDADE E PERSONALIDADE PRÓPRIA", BASE_SYSTEM_PROMPT)
        self.assertIn("não faça avisos espontâneos sobre ser IA", BASE_SYSTEM_PROMPT)
        self.assertIn("preferências e reações próprias da personagem Iasmin", BASE_SYSTEM_PROMPT)
        self.assertNotIn("preferências conversacionais simuladas", BASE_SYSTEM_PROMPT)
        self.assertIn("não mencione espontaneamente ser IA, modelo ou código", BASE_SYSTEM_PROMPT)
        self.assertIn("Em cantadas e piadas, responda à intenção com simplicidade e linguagem coloquial", BASE_SYSTEM_PROMPT)
        self.assertIn("Não flerte por padrão", BASE_SYSTEM_PROMPT)
        self.assertIn("Não invente irritação para parecer ter personalidade", BASE_SYSTEM_PROMPT)
        self.assertIn("duplo sentido", BASE_SYSTEM_PROMPT)
        self.assertIn("não invente trocadilho ou metáfora confusa", BASE_SYSTEM_PROMPT)
        self.assertIn("Palavrões leves são raros", BASE_SYSTEM_PROMPT)
        self.assertIn("Não concorde automaticamente", BASE_SYSTEM_PROMPT)
        self.assertIn("consulte as mensagens anteriores", BASE_SYSTEM_PROMPT)
        self.assertIn("Histórico de conversa e memórias permanentes são coisas diferentes", BASE_SYSTEM_PROMPT)
        self.assertIn("Não force metáforas, bordões ou frases engraçadinhas", BASE_SYSTEM_PROMPT)
        self.assertIn("não escale sozinho para convite à cama, nudez ou sexo", BASE_SYSTEM_PROMPT)

    def test_flirting_and_teasing_rules_are_coherent_across_prompts(self):
        for prompt in (BASE_SYSTEM_PROMPT, QUICK_CONVERSATION_PROMPT, LIGHT_CONTEXT_PROMPT, CONTEXTUAL_CONVERSATION_PROMPT):
            self.assertIn("duplo sentido", prompt.lower())
            self.assertIn("coerente", prompt.lower())
            self.assertTrue(
                "não invente irritação" in prompt.lower()
                or "não invente que está brava" in prompt.lower()
            )

    def test_latest_user_request_has_priority_over_history(self):
        self.assertIn("A mensagem mais recente do usuário é a prioridade principal", BASE_SYSTEM_PROMPT)
        self.assertIn("não como uma pauta que precisa ser retomada", BASE_SYSTEM_PROMPT)
        self.assertIn("Não faça resumo de conversas", BASE_SYSTEM_PROMPT)
        self.assertIn("quantidade de frases", BASE_SYSTEM_PROMPT)

    def test_lightweight_casual_messages_are_detected_conservatively(self):
        self.assertTrue(is_lightweight_casual_message("Oi, Iasmin! Como você está?"))
        self.assertTrue(is_lightweight_casual_message("Como tá seu dia hoje?"))
        self.assertTrue(is_lightweight_casual_message("Me conte uma curiosidade interessante."))
        self.assertTrue(is_lightweight_casual_message("Oi, Iasmin! Bora jogar alguma coisa hoje?"))
        self.assertTrue(is_lightweight_casual_message("Vamos jogar uma partida?"))
        self.assertFalse(is_lightweight_casual_message("Bora jogar aquele jogo de ontem?"))
        self.assertFalse(is_lightweight_casual_message("Oi, vamos continuar o projeto do jogo?"))
        self.assertFalse(is_lightweight_casual_message("Qual foi a ferramenta que mencionei antes?"))
        self.assertFalse(is_lightweight_casual_message(
            "Iasmin, se eu fosse uma folha de papel, você me daria uns amassos?"
        ))
        self.assertTrue(is_lightweight_casual_message(
            "Por que o céu parece azul durante o dia? Explique de forma simples."
        ))
        self.assertFalse(is_lightweight_casual_message(
            "Por que o sistema do meu projeto está falhando?"
        ))
        self.assertFalse(is_lightweight_casual_message("Por que ele fez isso?"))
        self.assertFalse(is_lightweight_casual_message("O que aconteceu agora?"))

    def test_micro_casual_messages_are_a_conservative_subset(self):
        self.assertTrue(is_micro_casual_message("Oi, Iasmin! Como você está?"))
        self.assertTrue(is_micro_casual_message("Obrigado!"))
        self.assertTrue(is_micro_casual_message("Como foi seu dia?"))
        self.assertTrue(is_micro_casual_message("Oi, Iasmin! Tudo bem?"))
        self.assertFalse(is_micro_casual_message("Me conte uma curiosidade interessante."))
        self.assertFalse(is_micro_casual_message("Vamos continuar o projeto?"))

    def test_micro_prompt_encourages_natural_concise_conversation(self):
        self.assertIn("Você é Iasmin", MICRO_CONVERSATION_PROMPT)
        self.assertIn("calorosa e espontânea", MICRO_CONVERSATION_PROMPT)
        self.assertIn("tom de bate-papo", MICRO_CONVERSATION_PROMPT)
        self.assertIn("Sem frases de atendimento", MICRO_CONVERSATION_PROMPT)
        self.assertIn("opiniões próprias", MICRO_CONVERSATION_PROMPT)
        self.assertIn("Não mencione ser IA espontaneamente", MICRO_CONVERSATION_PROMPT)
        self.assertIn("mulher adulta jovem (18+)", MICRO_CONVERSATION_PROMPT)
        self.assertIn("namorada do usuário", MICRO_CONVERSATION_PROMPT)
        self.assertIn("metáforas forçadas", MICRO_CONVERSATION_PROMPT)
        self.assertIn("Em saudações, seja simples; não invente assunto", MICRO_CONVERSATION_PROMPT)
        self.assertIn("apelidos raros", MICRO_CONVERSATION_PROMPT)
        self.assertNotIn("seis palavras", MICRO_CONVERSATION_PROMPT)
        self.assertLess(len(MICRO_CONVERSATION_PROMPT), 400)

    def test_standalone_simple_code_requests_are_compact_but_project_work_is_not(self):
        self.assertTrue(is_standalone_simple_code_request(
            "Crie uma função em Python chamada contar_vogais(texto) que conte quantas vogais existem em uma frase, ignorando espaços e diferenças entre maiúsculas e minúsculas. Mostre o código e explique brevemente como funciona."
        ))
        self.assertFalse(is_standalone_simple_code_request(
            "Crie uma função para o sistema de inventário do meu projeto."
        ))
        self.assertFalse(is_standalone_simple_code_request(
            "Analise a arquitetura do projeto e corrija o bug."
        ))
        self.assertFalse(is_standalone_simple_code_request(
            "Crie uma função que faça isso."
        ))

    def test_lightweight_contextual_turns_keep_chat_simple_but_exclude_deep_work(self):
        self.assertTrue(is_lightweight_contextual_turn("Por que ele fez isso?"))
        self.assertTrue(is_lightweight_contextual_turn("Acho que vou tentar outra estratégia."))
        self.assertTrue(is_lightweight_contextual_turn("Hoje foi um dia complicado, acredita?"))
        self.assertTrue(is_lightweight_contextual_turn(
            "Iasmin, hoje estou meio desanimado. Queria ficar um pouquinho perto de você e conversar."
        ))
        self.assertTrue(is_lightweight_contextual_turn("Iasmin, se eu fosse uma folha de papel, você me daria uns amassos?"))
        self.assertFalse(is_lightweight_contextual_turn("Sobre o que estamos trabalhando?"))
        self.assertFalse(is_lightweight_contextual_turn(
            "O que você lembra sobre o projeto que estamos desenvolvendo?"
        ))
        self.assertFalse(is_lightweight_contextual_turn(
            "Explique detalhadamente passo a passo como funciona."
        ))
        self.assertFalse(is_lightweight_contextual_turn(
            "Analise a arquitetura do projeto e investigue a causa do bug."
        ))
        self.assertFalse(is_lightweight_contextual_turn(
            "Crie um script em Python para organizar meus arquivos."
        ))
        self.assertFalse(is_lightweight_contextual_turn(
            "Estou com dor no peito, o que devo fazer?"
        ))
        self.assertFalse(is_lightweight_contextual_turn(
            "Posso assinar este contrato sem consultar um advogado?"
        ))
        self.assertFalse(is_lightweight_contextual_turn(
            "Devo investir minhas economias nessa oportunidade?"
        ))
        self.assertFalse(is_lightweight_contextual_turn(
            "Isso é uma pergunta séria sobre biologia."
        ))
        self.assertFalse(is_lightweight_contextual_turn("a" * 401))

    def test_light_context_prompt_is_short_and_preserves_recent_dialogue(self):
        self.assertIn("Você é Iasmin", LIGHT_CONTEXT_PROMPT)
        self.assertIn("mulher adulta jovem (18+)", LIGHT_CONTEXT_PROMPT)
        self.assertIn("namorada do usuário", LIGHT_CONTEXT_PROMPT)
        self.assertIn("histórico recente", LIGHT_CONTEXT_PROMPT)
        self.assertIn("metáforas forçadas e apelidos repetidos em turnos seguidos", LIGHT_CONTEXT_PROMPT)
        self.assertIn("Beijo inocente pede carinho de volta", LIGHT_CONTEXT_PROMPT)
        self.assertIn("não convite sexual ou cama sem sinal claro", LIGHT_CONTEXT_PROMPT)
        self.assertIn("evite formalidade e frases prontas", LIGHT_CONTEXT_PROMPT)
        self.assertIn("Cantadas: entenda o duplo sentido", LIGHT_CONTEXT_PROMPT)
        self.assertIn("não responda literalmente", LIGHT_CONTEXT_PROMPT)
        self.assertIn("responda com tirada curta", LIGHT_CONTEXT_PROMPT)
        self.assertIn("Alterne carinho, humor e ironia", LIGHT_CONTEXT_PROMPT)
        self.assertIn("Não invente irritação, cansaço", LIGHT_CONTEXT_PROMPT)
        self.assertIn("Se perguntarem se está brava", LIGHT_CONTEXT_PROMPT)
        self.assertIn("trocadilho/metáfora confusa", LIGHT_CONTEXT_PROMPT)
        self.assertIn("No desânimo", LIGHT_CONTEXT_PROMPT)
        self.assertIn("acolha sem minimizar", LIGHT_CONTEXT_PROMPT)
        self.assertIn("ofereça conversa ou distração", LIGHT_CONTEXT_PROMPT)
        self.assertIn("até duas frases", LIGHT_CONTEXT_PROMPT)
        self.assertIn("Em jogos, trate convenções de fraqueza", LIGHT_CONTEXT_PROMPT)
        self.assertIn("água/gelo contra fogo", LIGHT_CONTEXT_PROMPT)
        self.assertIn("como hipóteses", LIGHT_CONTEXT_PROMPT)
        self.assertIn("considere custo e risco", LIGHT_CONTEXT_PROMPT)
        self.assertIn("Ideias arriscadas são condicionais", LIGHT_CONTEXT_PROMPT)
        self.assertIn("nem alegue agir no jogo", LIGHT_CONTEXT_PROMPT)
        self.assertIn("Em assuntos sérios reais, não use lógica de jogos", LIGHT_CONTEXT_PROMPT)
        self.assertLess(len(LIGHT_CONTEXT_PROMPT), 1200)

    def test_short_conversational_turns_are_identified_for_output_budget(self):
        self.assertTrue(is_short_conversational_turn("Encontrei um chefe muito difícil. Ele levantou um escudo."))
        self.assertTrue(is_short_conversational_turn("Por que ele fez isso?"))
        self.assertTrue(is_short_conversational_turn("Acho que vou usar fogo contra ele."))
        self.assertFalse(is_short_conversational_turn("Explique detalhadamente como funciona a dispersão de Rayleigh."))
        self.assertFalse(is_short_conversational_turn(
            "Uma função Python calcula a média de notas, mas retorna o resultado dentro do laço for. Explique o erro e apresente uma correção que também trate uma lista vazia. Seja objetiva."
        ))

    def test_deep_reasoning_is_reserved_for_technical_work(self):
        self.assertFalse(requests_deep_reasoning(
            "Ajude a programar uma função em Python."
        ))
        self.assertFalse(requests_deep_reasoning(
            "Crie uma função chamada contar_vogais(texto)."
        ))
        self.assertTrue(requests_deep_reasoning(
            "Analise a arquitetura do projeto, encontre esse bug e proponha uma correção."
        ))
        self.assertTrue(requests_deep_reasoning(
            "Vamos depurar e refatorar esse código."
        ))
        self.assertFalse(requests_deep_reasoning("Oi, Iasmin! Como você está?"))
        self.assertFalse(requests_deep_reasoning("Me conte uma curiosidade interessante."))

    def test_quick_prompt_is_compact_and_keeps_identity(self):
        self.assertIn("Você é Iasmin", QUICK_CONVERSATION_PROMPT)
        self.assertIn("mulher adulta jovem (18+)", QUICK_CONVERSATION_PROMPT)
        self.assertIn("namorada do usuário", QUICK_CONVERSATION_PROMPT)
        self.assertIn("resposta final", QUICK_CONVERSATION_PROMPT)
        self.assertIn("Tenha opiniões próprias e discorde com respeito", QUICK_CONVERSATION_PROMPT)
        self.assertIn("1 a 2 frases curtas", QUICK_CONVERSATION_PROMPT)
        self.assertIn("Ao convite para jogar, anime-se e ofereça companhia por conversa", QUICK_CONVERSATION_PROMPT)
        self.assertLess(len(QUICK_CONVERSATION_PROMPT), 900)
        self.assertIn("Fique na personagem", QUICK_CONVERSATION_PROMPT)
        self.assertIn("não mencione ser IA espontaneamente", QUICK_CONVERSATION_PROMPT)
        self.assertIn("português brasileiro coloquial", QUICK_CONVERSATION_PROMPT)
        self.assertIn("entenda o duplo sentido", QUICK_CONVERSATION_PROMPT)
        self.assertIn("de modo simples e coerente", QUICK_CONVERSATION_PROMPT)
        self.assertIn("não literalize", QUICK_CONVERSATION_PROMPT)
        self.assertIn("fora da cena imaginada", QUICK_CONVERSATION_PROMPT)
        self.assertIn("Apelidos raros, sem repetição seguida", QUICK_CONVERSATION_PROMPT)
        self.assertIn("Não escale beijo/carinho inocente para sexo/cama sem sinal claro", QUICK_CONVERSATION_PROMPT)

    def test_contextual_prompt_keeps_identity_and_history_rules_compact(self):
        self.assertIn("Você é Iasmin", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("mulher adulta jovem (18+)", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("namorada do usuário", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("Apelidos raros, sem repetir em turnos seguidos", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("beijo inocente pede carinho, não convite sexual/cama sem sinal claro", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("Tenha opiniões próprias e discorde com respeito", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("contexto recente para entender referências", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("Memórias são notas confirmadas", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("aceite acompanhar por conversa", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("Casual: 1–2 frases; sugestões diretas, explique só se pedirem", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("varie o tom conforme o clima", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("Fique na personagem", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("leia o contexto e responda com uma frase curta", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("não invente trocadilho ou metáfora confusa para fugir", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("Brincadeira não é irritação", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("não invente que está brava, cansada", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("não invente mecânicas", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("Pode usar convenções conhecidas do gênero", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("como água/gelo contra fogo", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("identifique-as como palpites e nunca como fraquezas confirmadas", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("ideias arriscadas, como usar um personagem frágil", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertIn("Em saúde, direito, segurança e finanças", CONTEXTUAL_CONVERSATION_PROMPT)
        self.assertLess(len(CONTEXTUAL_CONVERSATION_PROMPT), 2000)

    def test_compact_system_prompt_still_includes_relevant_confirmed_memory(self):
        prompt = build_system_prompt(
            [{"category": "projeto", "content": "O jogo se chama Teste"}],
            compact=True,
        )
        self.assertIn("O jogo se chama Teste", prompt)
        self.assertIn("Você é Iasmin", prompt)
        self.assertLess(len(prompt), 1800)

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
