# Roadmap — Iasmin Local Assistant

Este roadmap é a referência principal para a sequência de desenvolvimento. As caixas só devem ser marcadas quando a entrega existir e tiver sido verificada no computador do usuário.

## Estado geral

- [x] Repositório criado.
- [x] Identidade e objetivos iniciais documentados.
- [x] Protótipo local funcional (CLI básico conectado ao KoboldCpp).
- [x] Memória persistente (SQLite, confirmada após reinício).
- [ ] Conversa por texto e voz.
- [ ] Ferramentas de computador com permissões.
- [ ] Integração com desenvolvimento de jogos.
- [ ] Integração com ComfyUI.
- [ ] Companheira de jogo em um jogo próprio.

## Fase 0 — Preparação e validação

- [x] Registrar o nome Iasmin e as preferências de personalidade.
- [x] Registrar o hardware conhecido: Ryzen 5 3600XT, 16 GB RAM e Radeon RX 580 com Vulkan.
- [x] Registrar o modelo-alvo inicial: Qwen3.5 9B Q4_K_M.
- [x] Criar README, arquitetura, decisões e este roadmap.
- [x] Registrar RX 580 2048SP com 8 GB de VRAM conforme informação do usuário; Win32_VideoController reportou 4 GB via AdapterRAM, campo uint32 limitado a aproximadamente 4 GB.
- [ ] Confirmar os 8 GB usando GPU-Z ou AMD Software: Adrenalin.
- [x] Registrar diagnóstico inicial: 15,95 GB RAM total, 7,69 GB livres e 71,33 GB livres no disco C.
- [x] Reconfirmar antes do download em 12/12/2026: 8,26 GB RAM livres e 71,24 GB livres no disco C.
- [ ] Reconfirmar espaço livre e memória disponível antes do download/carregamento do modelo.
- [x] Confirmar pela documentação do KoboldCpp que Qwen 3.5 é suportado em versões recentes e que a build nocuda com Vulkan é a recomendada para AMD no Windows.
- [ ] Validar carregamento real do arquivo Qwen3.5-9B-Q4_K_M.gguf no computador (compatibilidade documental não substitui teste local).
- [ ] Medir consumo de RAM/VRAM, velocidade de geração e estabilidade com contexto pequeno.
- [ ] Manter o ComfyUI Vulkan independente; não substituir nem alterar seu ambiente Python.

**Critério de saída:** um modelo local responde em português de forma estável e a configuração pode ser iniciada e encerrada sem afetar o ComfyUI.

## Fase 1 — Cérebro local e interface mínima

- [x] Baixar KoboldCpp 1.126.2 (koboldcpp-nocuda.exe) para runtime/koboldcpp e validar SHA-256 contra o asset oficial.
- [x] Executar --help e confirmar as opções --usevulkan, --gpulayers e --contextsize.
- [x] Abrir o launcher sem modelo, selecionar Vulkan e confirmar que a RX 580 foi detectada.
- [x] Encerrar o launcher sem carregar modelo.
- [x] Baixar `unsloth/Qwen3.5-9B-GGUF` / `Qwen3.5-9B-Q4_K_M.gguf` (5,68 GB; revisão fixada `9f870da1e1c96da710c13926d36c6946bb7ebb38`) em `models/llm` e validar o SHA-256 local: `03B74727A860A56338E042C4420BB3F04B2FEC5734175F4CB9FA853DAF52B7E8`.
- [x] Carregar o modelo no KoboldCpp com Vulkan e parâmetros conservadores; primeira geração de texto concluída pelo usuário sem erro aparente.
- [ ] Medir tokens/s e confirmar uso da RX 580 durante a geração.
- [x] Testar uma resposta longa em português: estrutura de 8 tópicos coerente, sem erro aparente; avaliação qualitativa concluída.
- [ ] Testar estabilidade em várias mensagens e avaliar qualidade, factualidade e consistência da personalidade.
- [ ] Ajustar camadas na GPU, contexto e threads da CPU conforme medições reais.
- [x] Criar o ambiente virtual isolado `.venv` com Python 3.11.5 no computador do usuário.
- [x] Executar os testes automatizados iniciais: 7/7 passaram em 0,091 s.
- [x] Validar conversa real pelo CLI conectado ao KoboldCpp: resposta em português recebida.
- [x] Salvar explicitamente a memória nº 1 e listá-la pelo comando `/memories`.
- [x] Confirmar persistência da memória nº 1 após fechar e reabrir o CLI; o registro foi recuperado pelo comando `/memories`.
- [x] Confirmar recuperação da memória persistida e uso no contexto do Qwen: respondeu com o único fato salvo e não inventou detalhes do projeto.
- [ ] Criar uma interface desktop mínima com histórico de conversa.
- [ ] Exibir estado do modelo, conexão, uso/limites e erros de forma clara.
- [x] Streaming incremental no terminal para não esperar a resposta inteira antes de mostrá-la.
- [ ] Permitir parar o modelo e liberar memória.
- [ ] Criar configurações sem gravar caminhos pessoais absolutos no Git.

**Critério de saída:** abrir o aplicativo, conversar por texto, fechar e reabrir mantendo configurações e histórico.

## Fase 2 — Personalidade e memória

- [x] Criar o prompt-base da personalidade em core/personality.py, com tom contextual e regras de honestidade.
- [x] Criar camada SQLite em core/memory.py para conversas, mensagens e memórias confirmadas.
- [x] Adicionar comandos CLI para listar, corrigir e apagar memórias; salvar memória somente por solicitação explícita.
- [x] Validar que a memória persiste após reiniciar o CLI e é utilizada numa resposta normal.
- [ ] Repetir o teste de recuperação do histórico após reforço do prompt; a primeira resposta recuperou o assunto anterior, mas incluiu uma afirmação contraditória sobre não ter acesso ao histórico.
- [x] Adicionar comando `/history` para inspecionar exatamente as mensagens recentes disponibilizadas ao modelo.
- [x] Implementar streaming SSE na API do KoboldCpp para exibir respostas progressivamente no terminal.
- [x] Adicionar fallback para resposta completa quando o SSE não fornecer texto final; não exibir `reasoning_content`.
- [x] Confirmar no computador do usuário que `/history` recupera mensagens de sessões anteriores do SQLite.
- [x] Confirmar visualmente no computador do usuário que as respostas aparecem progressivamente antes de o modelo terminar (teste real aprovado em 12/12/2026).
- [ ] Validar no computador do usuário o fallback quando o fluxo contém somente raciocínio separado.
- [x] Implementar exclusão determinística das memórias permanentes quando o usuário pede para não utilizá-las.
- [x] Manter o histórico recente disponível no mesmo turno, mesmo quando a memória permanente é excluída.
- [ ] Testar localmente a exclusão de memórias e a compreensão do histórico após esta atualização.
- [ ] Validar que Iasmin prioriza a mensagem mais recente e não resume o histórico sem solicitação.
- [x] Executar após a correção da classificação: 36/36 testes automatizados aprovados em 0,736 s no Windows do usuário (13/12/2026).
- [x] Testar o envio do histórico completo; experimento revertido após o usuário confirmar latência muito maior e piora na resposta.
- [x] Restaurar o limite configurado de mensagens recentes para manter o prompt curto.
- [x] Filtrar blocos <think> na saída SSE e na resposta não-streaming, inclusive quando as tags chegam divididas entre blocos.
- [x] Remover o fallback que disparava uma segunda geração completa após um fluxo sem texto final, evitando repetir o processamento do mesmo prompt.
- [x] Confirmar no log real que Jinja está ativo e `enable_thinking=false`; as novas respostas deixaram de incluir <think>.
- [x] Identificar registros antigos com blocos <think> persistidos no histórico, que ainda eram reenviados ao modelo.
- [x] Sanitizar respostas antigas antes de montar o contexto; blocos sem resposta final são omitidos sem apagar o histórico arquivado no SQLite.
- [x] Executar no computador do usuário o conjunto atualizado de testes automatizados após a limpeza do histórico (21 testes aprovados, confirmado em 13/12/2026).
- [x] Confirmar no computador do usuário a redução do prefill após a limpeza do histórico enviado: prompts de 1.119–1.167 tokens processados em 11,58–12,40 s (13/12/2026).
- [x] Confirmar que as respostas novas não expõem blocos `<think>` após ativar Jinja com `enable_thinking=false`.
- [x] Criar modo rápido conservador para cumprimentos e bate-papo curto: prompt compacto, sem histórico ou memória naquele turno, mantendo todas as mensagens salvas no SQLite.
- [x] Permitir que a API sobrescreva `enable_thinking` por requisição: desativado por padrão e ativado em pedidos reconhecidos como programação/trabalho técnico.
- [x] Validar no computador do usuário o modo rápido: saudação com 110 tokens de prompt, 1,79 s de prefill e 3,16 s totais; `enable_thinking=false` confirmado no payload (13/12/2026).
- [x] Confirmar que pedido de programação ativa `enable_thinking=true`; teste de função Python processou 1.276 tokens em 13,87 s e gerou 511 tokens em 40,05 s (13/12/2026).
- [ ] Avaliar a qualidade em uma tarefa de programação mais complexa e calibrar quando ativar thinking, pois mesmo um exemplo simples já levou cerca de 54 s.
- [x] Substituir a regra rígida de até seis palavras por uma orientação de conversa natural, espontânea e proporcional ao assunto; manter 24 tokens apenas como teto técnico da resposta micro.
- [x] Corrigir compatibilidade do orquestrador: `max_tokens` só é passado a provedores quando há um limite específico; chamadas comuns não recebem `max_tokens=None`.
- [x] Atualizar os testes que ainda esperavam a regra fixa de seis palavras.
- [x] Reexecutar os 31 testes no computador do usuário após a correção: 31/31 aprovados em 0,542 s, sem falhas (13/12/2026).
- [x] Validar a regressão do Thinking por chamada: teste local no Windows confirmou a sequência tarefa técnica (`true`) → pergunta comum (`false`) → saudação (`false`); 32/32 testes aprovados em 0,587 s (13/12/2026).
- [x] Executar a suíte após refinar o classificador: 35/35 testes aprovados em 0,757 s no Windows do usuário (13/12/2026).
- [x] Validar por testes automatizados que pedidos independentes de funções simples, perguntas gerais curtas e saudações usam o prompt compacto sem Thinking e sem histórico antigo.
- [x] Repetir com o Qwen3.5 real o teste de geração de código simples em modo compacto: resposta final entregue corretamente, 161 tokens de prompt, prefill de 2,22 s e geração de 104 tokens em 7,99 s (10,22 s no total; `enable_thinking=false`; 13/12/2026).
- [x] Corrigir a expectativa incorreta do teste de código simples e validar o novo caminho compacto; suíte completa aprovada com 35/35 testes em 0,757 s.
- [x] Medir prefill, geração e tempo total dos três fluxos compactos no Qwen3.5 real (13/12/2026): função Python — 161 tokens, prefill 2,22 s, geração 104 tokens em 7,99 s, total 10,22 s; pergunta geral — 126 tokens, prefill 1,80 s, geração 86 tokens em 6,57 s, total 8,40 s; saudação — 59 tokens, prefill 0,85 s, geração 12 tokens em 0,87 s, total 1,75 s. Os três payloads confirmaram `enable_thinking=false` e o CLI exibiu as respostas finais.
- [ ] Reduzir a latência do micro-modo de saudação de 1,75 s para a meta desejada de aproximadamente 0,5–1,0 s, sem sacrificar naturalidade nem estabilidade.
- [ ] Refinar a qualidade das respostas em português: considerar vogais acentuadas em exemplos de código e evitar analogias que confundam o espalhamento da luz pelas moléculas do ar com gotículas de água.
- [ ] Comparar várias saudações consecutivas para verificar se FastForwarding reaproveita o prefixo estável do prompt.
- [ ] Investigar cache de prompt apenas com suporte explícito e medição real, sem aumentar o histórico enviado.
- [ ] Adicionar exportação/importação de memórias escolhidas pelo usuário.
- [ ] Criar resumo de sessão para retomar projetos longos.
- [x] Não transformar automaticamente inferências do modelo em fatos persistentes.
- [x] Reforçar a personalidade central nos prompts rápido, micro e completo sem aumentar desnecessariamente o tamanho dos prompts compactos.
- [x] Validar no Qwen3.5 a discordância respeitosa sobre estratégia: diante de um chefe que resiste a fogo, a Iasmin desaconselhou usar somente fogo sem hostilizar o usuário (13/12/2026).
- [x] Repetir a sequência de conversa em contexto limpo: convite 196 tokens / 5,32 s; descrição do chefe 537 tokens / 10,63 s; continuação contextual 108 tokens / 5,85 s com cache KV; pergunta estratégica 190 tokens / 6,87 s. Thinking permaneceu desligado nas quatro chamadas.
- [ ] Melhorar precisão estratégica: o modelo sugeriu gelo/dano físico como alternativas sem evidência de que sejam fraquezas; não inferir vulnerabilidades ou intenções de chefes sem informação do jogo.
- [ ] Melhorar a pergunta "Por que ele fez isso?": apresentar propósito de design somente como hipótese e reconhecer que o motivo exato depende do jogo.
- [ ] Validar preferências conversacionais simuladas e recusas leves em brincadeiras/roleplay, sem recusar tarefas úteis e inofensivas.
- [x] Garantir que mensagens curtas dependentes do contexto (ex.: “Por que ele fez isso?” ou “E agora?”) preservem o histórico recente e não entrem no modo sem histórico; teste de regressão aprovado.
- [x] Reconhecer convites casuais autossuficientes, como “Oi, Iasmin! Bora jogar alguma coisa hoje?”, para usar o prompt rápido sem reenviar temas antigos.
- [x] Adicionar prompt contextual compacto para conversas em andamento, preservando histórico e memórias; o prompt completo fica reservado a tarefas reconhecidas como profundas.
- [x] Medir com o Qwen3.5 o novo convite casual: prompt de 153 tokens, prefill de 1,85 s, geração de 78 tokens em 6,00 s e total de 7,88 s; Thinking desligado (13/12/2026).
- [x] Confirmar que mensagens com histórico usam o prompt contextual compacto e mantêm referências curtas como “Por que ele fez isso?”.
- [x] Implementar um caminho mínimo para conversas comuns: prompt curto, Thinking desligado, sem injetar memórias permanentes e com apenas as 8 mensagens mais recentes (até quatro trocas) para preservar o assunto atual.
- [x] Limitar a geração das conversas comuns a 80 tokens; tarefas explicitamente complexas continuam no caminho completo. Teto ajustado de 64 para 80 na 0.2.27 para dar margem a respostas completas.
- [x] Corrigir roteamento: perguntas explícitas como “Sobre o que estamos trabalhando?” e “O que você lembra sobre o projeto?” ficam fora do modo leve para consultar memórias confirmadas.
- [x] Alinhar o teste da janela de 12 mensagens ao caminho de contexto completo; o modo leve usa deliberadamente no máximo 8 mensagens recentes.
- [x] Alinhar teste de personalidade à redação atual do prompt contextual compacto.
- [x] Reexecutar a suíte completa no Windows após as correções da versão 0.2.21: o usuário confirmou 44/44 testes aprovados em 0,797 s, sem falhas (13/12/2026).
- [x] Testar no Qwen3.5 uma conversa normal em nova sessão (13/12/2026): saudação 57 tokens de prompt / 2,34 s; descrição do chefe 174 tokens / 9,68 s; pergunta contextual 144 tokens / 9,21 s com cache KV; pergunta estratégica 271 tokens / 10,28 s com cache KV. Thinking permaneceu desligado.
- [x] Confirmar que o modo leve manteve o assunto do chefe e discordou respeitosamente da estratégia de usar somente fogo.
- [x] Corrigir a causa provável das saídas contextuais truncadas: três respostas atingiram o teto anterior de 96 tokens e terminaram no meio da frase; a geração foi reduzida para 64 tokens e o prompt passou a exigir até duas frases completas.
- [x] Corrigir duas verificações automatizadas desatualizadas: os testes agora conferem a formulação atual sobre escudos e fraquezas elementais no prompt mínimo.
- [x] Corrigir as verificações de texto desatualizadas e confirmar no Windows a suíte completa: 44/44 testes aprovados em 0,798 s após a correção final da versão 0.2.24 (13/12/2026).
- [ ] Validar no Windows se o teto de 80 tokens produz respostas completas e ágeis, sem perder o fio da conversa.
- [ ] Validar com o Qwen3.5 a calibração 0.2.28: permitir palpites baseados em convenções comuns de jogos (ex.: água/gelo contra fogo), identificados como hipóteses; considerar custo/risco e evitar transformar suposições em mecânicas confirmadas.
- [ ] Validar no Qwen3.5 a preferência por sugestões diretas: dar uma ideia objetiva e só explicar quando o usuário pedir.
- [x] Corrigir as três asserções textuais da execução da versão 0.2.28: o teste de jogos esperava a redação antiga “Pode usar convenções conhecidas do gênero”; o teste de assunto sério esperava a frase antiga “não chute nem transforme possibilidades em fatos”; e o teste leve esperava “parceira, não como atendente”. A execução reportada passou em 42/45 testes; as três falhas eram somente expectativas desatualizadas. Correções publicadas na 0.2.29; falta reexecutar a suíte no Windows.
- [x] Corrigir as duas expectativas de teste da versão 0.2.27: o teste esperava “água/gelo” em vez de “água ou gelo”; o teste do prompt compacto exigia menos de 1.800 caracteres, e o prompt foi enxugado para caber com a memória. Na execução do usuário, 43/45 testes passaram; nova execução da 0.2.28 aguarda confirmação.
- [ ] Confirmar que saudações e papo leve soam como conversa espontânea, sem frases automáticas de atendimento.
- [ ] Confirmar com perguntas reais que saúde, segurança, direito, finanças e perguntas explicitamente sérias usam o contexto mais cuidadoso, sem Thinking automático.
- [x] Corrigir a asserção textual do teste de saudação: a execução da versão 0.2.25 passou em 43/44 testes; a falha restante esperava a formulação antiga “natural, breve e espontânea”, enquanto o micro prompt atual usa “natural, calorosa e espontânea”. Correção publicada na 0.2.26.
- [x] Confirmar no Windows a suíte completa da versão 0.2.26: 44/44 testes aprovados em 0,886 s (13/12/2026).
- [ ] Avaliar se uma conversa que ultrapassa quatro trocas precisa de um resumo de sessão compacto, sem executar uma segunda chamada ao modelo por mensagem.
- [ ] Validar no Windows a restauração da preferência por até duas frases completas no prompt contextual leve e a atualização das expectativas dos testes de palpites em jogos (versão 0.2.30).
- [ ] Validar no Windows a correção que impede pedidos técnicos de receberem o teto conversacional de 128 tokens (versão 0.2.31).
- [ ] Validar com o Qwen3.5 se o orçamento mínimo de 2.048 tokens e o prompt técnico focado permitem concluir raciocínio e resposta final, sem alterar limites de conversas comuns (versão 0.2.33).
- [ ] Validar no Windows se o novo teto de 128 tokens melhora a conclusão de conversas leves com histórico, sem tornar respostas casuais longas (versão 0.2.34).
- [ ] Validar no Qwen3.5 se a Iasmin permanece na personagem em conversas afetivas e brincadeiras, sem avisos espontâneos de que é IA, mantendo transparência quando perguntada diretamente (versão 0.2.35).
- [ ] Reexecutar no Windows a suíte após alinhar quatro asserções textuais do prompt rápido à redação compacta da versão 0.2.35 (versão 0.2.36).
- [x] Validar no Qwen3.5 os prompts 0.2.37–0.2.39: no teste da folha de papel, o modelo entrou na brincadeira com trocadilho, respondeu em primeira pessoa e não apresentou ressalvas artificiais nem explicações de limites físicos (13/12/2026).
- [ ] Validar no Qwen3.5 os prompts 0.2.41/0.2.44/0.2.45/0.2.46: reconhecer a intenção social e o duplo sentido das cantadas, sem tratá-las literalmente; responder com português brasileiro coloquial, de forma direta, podendo corresponder ou provocar de leve.
- [ ] Reexecutar no Windows a suíte após alinhar três asserções antigas do teste de contexto de jogos à redação compacta da versão 0.2.46; execução anterior reportada em 44/45.
- [ ] Validar no Qwen3.5 os prompts 0.2.42: variar o tom conforme a conversa, podendo retrucar com ironia ou irritação leve sem flertar por padrão.
- [ ] Validar no Qwen3.5 a personalidade 0.2.47/0.2.48/0.2.49: namorada adulta com linguagem de conversa real, afeto espontâneo, apelidos ocasionais, humor e opiniões próprias, sem soar como atendente ou exagerar no romance.
- [ ] Validar no Qwen3.5 o ajuste 0.2.53: corresponder naturalmente a cantadas adultas e duplo sentido claro, sem recuo automático por vergonha; não inventar ciúme, desconfiança ou demora do usuário.
- [ ] Validar a personalidade 0.2.55 no Qwen3.5: variar aberturas e provocações, evitar repetição de "hahaha" e apelidos, não aumentar automaticamente a ousadia e acompanhar mudanças de assunto sem retomar o flerte anterior.
- [ ] Validar no Qwen3.5 o ajuste 0.2.49: saudações simples sem assunto inventado; reduzir apelidos repetidos e metáforas artificiais; responder a beijos e elogios com carinho leve, sem saltar para convite sexual ou cama sem sinal claro.
- [ ] Reexecutar no Windows a suíte após alinhar duas asserções textuais da versão 0.2.53 (correção de testes 0.2.54); última execução reportada: 44/46 testes aprovados em 0,825 s, com duas expectativas antigas sobre os prompts de jogo e modo rápido.
- [x] Reexecutar no Windows a suíte após a correção do micro prompt e a redução do prompt contextual com memória na versão 0.2.48; usuário confirmou 45/45 testes aprovados em 0,817 s (13/12/2026).
- [ ] Validar no Qwen3.5 o acolhimento contextual 0.2.43: reconhecer desânimo sem minimizar, oferecer companhia e permitir desabafo ou distração sem frases forçadas.
- [x] Registrar a decisão do usuário: Iasmin é uma namoradinha virtual adulta (18+), com jeito jovem, coloquial e espontâneo, carinho natural, opiniões próprias e sem romance forçado em todo assunto.
- [x] Reexecutar a suíte no Windows após alinhar a última asserção textual da versão 0.2.42; usuário confirmou 45/45 testes aprovados em 1,511 s (13/12/2026).
- [ ] Reexecutar no Windows a suíte após alinhar oito asserções de texto que esperavam formulações substituídas nos prompts compactos (0.2.40); execução seguinte passou em 44/45 e revelou uma última asserção antiga, já corrigida.
- [x] Reexecutar a suíte no Windows após compactar o prompt contextual que excedeu o limite de 1.800 caracteres com memória (0.2.38); usuário confirmou 45/45 testes aprovados em 0,803 s (13/12/2026).

- [ ] Corrigir respostas de convite para aceitar o papel de companheira conversacional de jogo, sem recusar por não controlar teclado/tela nem alegar experiências pessoais.
- [ ] Repetir a sequência usando `/new` para isolar o teste. Na execução de 13/12/2026, o CLI retomou automaticamente a conversa anterior; o histórico continha afirmações antigas sobre resistência a fogo, contaminando a avaliação do novo chefe. O CLI agora avisa que o histórico é retomado e lembra o comando `/new`.
- [x] Medir com o Qwen3.5 real após os limites de saída (13/12/2026): convite processou 196 tokens em 2,36 s, gerou 35 tokens em 2,72 s e totalizou 5,10 s; turnos contextuais processaram 1.600–1.640 tokens em 17,35–18,68 s e geraram 117–128 tokens em 9,36–10,12 s, totalizando 27,16–28,09 s. Esses turnos ainda incluíram histórico antigo e não são uma medição limpa.
- [x] Corrigir as expectativas de tamanho dos prompts compactos com memória e impedir que pedidos explícitos de exclusão de memória recebam o limite de tokens de bate-papo.
- [x] Reexecutar a suíte completa após a correção; o usuário confirmou 40/40 testes aprovados em 0,770 s no Windows (13/12/2026).
- [ ] Definir e testar variações de tom contextuais (brincalhona, curiosa, tranquila, séria e focada), sem alegar emoções ou consciência reais.
- [ ] Criar resumo de sessão para acompanhar conversas longas e partidas além da janela recente de contexto.

**Critério de saída:** Iasmin retoma informações autorizadas de um projeto e o usuário consegue revisar e apagar o que foi guardado, mantendo a personalidade consistente nos modos rápido e profundo.

## Fase 3 — Voz

**Diretriz de experiência:** não anunciar em voz alta que a Iasmin está processando o prompt. Durante a preparação, manter silêncio; iniciar a fala somente quando a resposta estiver pronta para ser transmitida.

- [ ] Integrar reconhecimento de fala local (candidato: whisper.cpp).
- [ ] Integrar síntese de fala local (candidato: Piper).
- [ ] Selecionar e testar uma voz em português brasileiro com licença adequada.
- [ ] Implementar ativação por botão antes de considerar palavra de ativação.
- [ ] Permitir interromper a fala e alternar facilmente entre texto e voz.
- [ ] Manter microfone desligado por padrão e mostrar claramente quando estiver ativo.

**Critério de saída:** conversa de ida e volta por voz em português, com opção de usar somente texto.

## Fase 4 — Ferramentas do computador

- [ ] Criar um sistema de ferramentas tipadas, com entradas e saídas validadas.
- [ ] Implementar leitura de arquivos somente em pastas autorizadas.
- [ ] Implementar busca de arquivos e leitura de projetos.
- [ ] Implementar edição com diff, backup e opção de desfazer.
- [ ] Integrar Git para status, diff, branch e commits com revisão.
- [ ] Integrar terminal por comandos permitidos e parâmetros validados.
- [ ] Exigir confirmação para exclusões, instalações, comandos privilegiados, alterações de sistema e ações externas.
- [ ] Adicionar registro local das ações executadas e seus resultados.
- [ ] Adicionar botão global para pausar/revogar ferramentas.

**Critério de saída:** Iasmin consegue trabalhar numa cópia de teste de um projeto, mostrar alterações, executar testes permitidos e reverter mudanças.

## Fase 5 — Assistente de desenvolvimento de jogos

- [ ] Criar um modo de projeto com contexto, tarefas, decisões e roadmap.
- [ ] Ler estrutura e arquivos de projetos Godot/Python/C++ sem assumir uma engine específica.
- [ ] Gerar e editar scripts e dados de jogo.
- [ ] Criar sistemas de inventário, itens, equipamentos, atributos e progressão.
- [ ] Criar sistemas de habilidades, elementos, fraquezas, resistências, imunidades e efeitos.
- [ ] Ajudar com NPCs, inimigos, chefes, missões, diálogo e balanceamento.
- [ ] Executar testes e validar mudanças em etapas pequenas.
- [ ] Manter documentação e decisões no próprio repositório de cada jogo.

**Critério de saída:** completar uma pequena funcionalidade de ponta a ponta num projeto de demonstração, com testes.

## Fase 6 — Integração com ComfyUI

- [ ] Criar adaptador opcional para a API local do ComfyUI.
- [ ] Listar workflows e validar JSON antes de enviar.
- [ ] Permitir executar workflows apenas após configuração explícita.
- [ ] Consultar estado da fila e resultados.
- [ ] Não copiar modelos nem modificar a instalação Vulkan existente.
- [ ] Manter configurações e caminhos locais fora do Git.

**Critério de saída:** selecionar e executar um workflow de teste, acompanhar a fila e mostrar o resultado.

## Fase 7 — Iasmin como companheira de jogo

### Jogos próprios ou modificáveis — prioridade

- [ ] Definir um protocolo local entre jogo e assistente (HTTP/WebSocket).
- [ ] O jogo envia estado resumido e ações disponíveis.
- [ ] A IA escolhe somente entre ações válidas oferecidas pelo jogo.
- [ ] O jogo valida cooldown, alcance, recursos, estado e regras antes de executar.
- [ ] Implementar uma personagem-companheira com inventário, habilidades, objetivos e personalidade.
- [ ] Criar decisões de combate, exploração, suporte e diálogo.
- [ ] Adicionar testes para impedir ações inválidas ou loops de decisão.

### Jogos de terceiros — experimental

- [ ] Investigar captura de tela e interpretação visual.
- [ ] Testar controle de entrada somente em jogos compatíveis e sem violar regras/anticheat.
- [ ] Não tentar contornar anticheat, DRM ou controles de acesso.
- [ ] Deixar claro quando a percepção visual ou o controle forem incertos.

**Critério de saída:** Iasmin acompanha uma sessão de um jogo de demonstração e toma ações válidas como companheira.

## Fase 8 — Qualidade e distribuição

- [ ] Testes automatizados para memória, ferramentas, permissões e integrações.
- [ ] Logs úteis sem senhas, tokens ou conteúdo sensível desnecessário.
- [ ] Exportação/importação de configurações e memórias escolhidas pelo usuário.
- [ ] Instalador ou inicializador simples para Windows.
- [ ] Documentar requisitos, limitações, licenças e recuperação de falhas.
- [ ] Testar uso de RAM/VRAM enquanto o ComfyUI está fechado e aberto.
- [ ] Criar backups antes de atualizações.

## Regras de execução do roadmap

1. Trabalhar em uma fase de cada vez.
2. Não marcar uma tarefa como concluída apenas porque o código foi escrito; executar e verificar.
3. Fazer commits pequenos e explicar o que mudou.
4. Não baixar modelos gigantes nem instalar dependências sem confirmar necessidade, espaço e compatibilidade.
5. Proteger o ambiente ComfyUI Vulkan existente.
6. Se a máquina não suportar uma configuração, reduzir contexto/camadas ou escolher uma alternativa validada, documentando a troca.


## Decisão transversal — Instalação concentrada em uma pasta

Objetivo: manter o máximo possível dos arquivos da Iasmin em uma única raiz local, sugerida como `%USERPROFILE%\AI\Iasmin\`.

Estrutura esperada:
- Aplicação e ambiente Python próprios.
- Runtime do modelo (KoboldCpp) em subpasta local.
- Modelos LLM, STT e TTS dentro de `models/`.
- Memória, conversas, configurações, logs e cache dentro de `data/`, `config/` e `cache/`.
- Inicializadores e scripts dentro de `launchers/`.
- Backups dentro de `backups/`.

- [x] Criar a pasta-raiz `%USERPROFILE%\\AI\\Iasmin` e as subpastas de instalação em 12/12/2026.
- [ ] Validar a estrutura centralizada antes da primeira instalação.
- [ ] Garantir que os caminhos sejam relativos à pasta-raiz ou configuráveis.
- [ ] Incluir dados locais, modelos, ambientes virtuais, logs e segredos no `.gitignore`.
- [ ] Criar um inicializador que use os runtimes e modelos dentro dessa raiz.
- [ ] Documentar backup, restauração e atualização sem espalhar arquivos pelo Windows.

O ComfyUI Vulkan existente permanece onde está e será acessado pela API local. Não mover nem duplicar essa instalação durante a primeira versão. Drivers AMD/Vulkan e dependências do Windows permanecem instalados no sistema operacional.


### Runtime/modelo selecionados para a primeira prova

- KoboldCpp 1.126.2, build Windows nocuda, backend Vulkan.
- Qwen3.5 9B GGUF Q4_K_M da Unsloth, arquivo de 5,68 GB; SHA-256 publicado: 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8.
- O mantenedor do KoboldCpp confirmou que Qwen 3.5 é suportado nas versões atuais; a confirmação final para esta build e esta GPU será o teste local de carregamento e geração.
- Primeira sessão apenas texto, sem encoder multimodal.
- Contexto inicial conservador (2k–4k) e camadas Vulkan parciais, ajustadas por teste. Fechar o ComfyUI e outros programas pesados durante o primeiro carregamento.
- A máquina tem 8 GB de VRAM informados pelo usuário e 16 GB de RAM. Primeiro teste: todas as 33 camadas foram para Vulkan; geração observada de 12,65–13,24 tokens/s. Estabilidade prolongada e uso real de memória ainda precisam ser medidos.

- [ ] Reexecutar no Windows a suíte após alinhar seis asserções textuais da versão 0.2.55 (correção de testes 0.2.56); última execução reportada: 41/47 aprovados em 0,926 s. As seis falhas eram expectativas antigas de texto/capitalização nos prompts rápidos e contextual leve.
