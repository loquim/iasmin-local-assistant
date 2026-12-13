# Registro de decisões

Este arquivo registra decisões confirmadas pelo usuário. Mudanças futuras devem acrescentar uma nova entrada, em vez de apagar silenciosamente o histórico.

## D-001 — Nome e propósito

**Decisão:** o nome inicial da assistente é Iasmin.

**Motivo:** criar uma assistente local com personalidade, memória, voz, ferramentas e capacidade de colaborar em projetos e jogos.

## D-002 — Personalidade equilibrada

**Decisão:** personalidade natural e equilibrada. Iasmin pode ser casual, engraçada, séria, estratégica, meiga ou afetuosa conforme o contexto. Não deve manter um tom romântico constante.

## D-003 — Autonomia proativa

**Decisão:** Iasmin pode tomar iniciativas dentro de permissões previamente configuradas.

**Limite:** ações destrutivas, instalações, mudanças importantes no sistema, comandos privilegiados e ações externas exigem confirmação explícita. O usuário pode pausar ou revogar permissões.

## D-004 — Texto e voz

**Decisão:** oferecer comunicação por texto e por voz, com possibilidade de alternar entre elas.

**Direção:** priorizar reconhecimento e síntese de fala locais.

## D-005 — Execução local e custo

**Decisão:** priorizar soluções gratuitas, locais e sem mensalidade, evitando dependência obrigatória de APIs pagas.

## D-006 — Modelo inicial de 9B

**Decisão:** começar os testes diretamente com um modelo de aproximadamente 9 bilhões de parâmetros, alvo inicial Qwen3.5 9B GGUF Q4_K_M.

**Observação:** compatibilidade, consumo e velocidade devem ser medidos no hardware real. A escolha poderá mudar se o modelo não funcionar de maneira estável.

## D-007 — Hardware de referência

**Decisão:** planejar para Windows 11, AMD Ryzen 5 3600XT, 16 GB de RAM e Radeon RX 580 com Vulkan.

## D-008 — Memória persistente

**Decisão:** a assistente deve preservar contexto de conversas, projetos, roadmaps e decisões, com mecanismo para revisar, corrigir, exportar e excluir memórias.

## D-009 — Ajuda com desenvolvimento de jogos

**Decisão:** Iasmin deve ajudar a planejar, criar, editar, testar e depurar sistemas de jogos, incluindo inventário, equipamentos, atributos, elementos, resistências, habilidades, inimigos, NPCs, missões e balanceamento.

## D-010 — Participação em jogos

**Decisão:** objetivo de permitir que Iasmin jogue junto com o usuário, especialmente como companheira em jogos próprios ou instrumentados.

**Direção:** o jogo fornece estado e ações válidas; o jogo valida e executa as decisões. Automação de jogos de terceiros é experimental e deve respeitar regras e anticheat.

## D-011 — Integração com ComfyUI

**Decisão:** permitir integração opcional com a instalação ComfyUI Vulkan já existente, sem modificar ou substituir seu ambiente.

## D-012 — Romance/companhia ficcional opcional

**Decisão:** incluir no planejamento um recurso opcional de afeto, flerte e roleplay romântico ficcional, configurável e desativável, com limites definidos. Personagens do roleplay romântico devem ser adultas.

## D-013 — Repositório independente

**Decisão:** manter a Iasmin em um repositório próprio, independente do Midgard Pixel Studio, Midgard Game Engine e ComfyUI.

## D-014 — Estado do repositório

**Decisão:** usar este repositório como fonte de verdade para o código, documentação, roadmap e decisões da Iasmin.

**Observação:** não armazenar modelos grandes, arquivos pessoais, senhas, tokens ou banco de memória pessoal no Git.

## D-015 — Instalação concentrada em uma pasta

**Decisão:** manter o máximo possível dos componentes da Iasmin dentro de uma única pasta-raiz no Windows, sugerida como %USERPROFILE%\AI\Iasmin\.

**Inclui:** código, ambiente Python, runtime do modelo, modelos LLM/STT/TTS, configurações, memória, conversas, logs, cache, backups e inicializadores.

**Exceções:** drivers AMD/Vulkan e dependências do Windows permanecem no sistema. O ComfyUI Vulkan existente não será movido nem duplicado; a integração será feita pela API local.

## D-016 — Diagnóstico de hardware confirmado

**Data:** 12/12/2026.

**Resultado:** Windows identificou AMD Radeon RX 580 2048SP e driver 31.0.21925.1001. O usuário informou que a placa possui 8 GB de VRAM. A consulta Win32_VideoController.AdapterRAM reportou 4 GB, mas essa propriedade é uint32 e não consegue representar valores acima de 4.294.967.295 bytes; portanto, não confirma uma placa de 4 GB. O sistema reportou 15,95 GB de RAM total, 7,69 GB livres no momento da medição e 71,33 GB livres no disco C. A pasta existente do ComfyUI Vulkan foi encontrada em %USERPROFILE%\AI\ComfyUI-Vulkan.

**Implicações:** usar o modelo 9B em quantização GGUF Q4_K_M com offload parcial entre Vulkan e CPU. Começar com contexto reduzido e fechar o ComfyUI durante os primeiros testes de carga para reduzir pressão de memória. Confirmar o espaço livre novamente antes do download.

## D-017 — Runtime e arquivo do primeiro modelo

**Decisão:** primeira tentativa com KoboldCpp 1.126.2 para Windows, build koboldcpp-nocuda.exe, backend Vulkan, e Qwen3.5 9B GGUF Q4_K_M da Unsloth.

**Resultado do teste:** modelo carregado e primeira geração concluída localmente; 33/33 camadas foram descarregadas para Vulkan. Geração medida: 12,65–13,24 tokens/s. Ver CHANGELOG para o diagnóstico completo.

## D-018 — Divergência na medição de VRAM

**Decisão:** considerar 8 GB de VRAM na RX 580 2048SP conforme informação do usuário, até confirmação por ferramenta adequada. A leitura WMI de 4 GB não comprova que a placa tenha somente 4 GB.

## D-019 — Primeiro núcleo conversacional sem dependências externas

**Decisão:** iniciar com um CLI Python usando somente biblioteca padrão, conectado à API local OpenAI-compatível do KoboldCpp. Criar interface desktop depois que o fluxo de conversa e memória estiver validado.

**Motivo:** testar o núcleo antes de adicionar dependências e complexidade de UI, preservando o ambiente do ComfyUI.

## D-020 — Memória de longo prazo explícita

**Decisão:** o histórico de conversas pode ser salvo automaticamente no banco local, mas memórias duradouras só são adicionadas quando o usuário pedir explicitamente por meio de um comando da aplicação. Memórias devem poder ser listadas, corrigidas e apagadas.

**Motivo:** evitar transformar inferências, brincadeiras ou informações passageiras em fatos persistentes.


## D-021 — Processamento silencioso antes da resposta

**Decisão:** não exibir nem narrar uma mensagem como “Iasmin está processando” a cada interação. Durante o processamento do prompt (prefill), a assistente deve permanecer em silêncio; quando começar a resposta, a saída de voz poderá iniciar normalmente.

**Motivo:** evitar uma experiência repetitiva e artificial quando a comunicação por voz for implementada. O tempo de preparação existe antes da geração dos tokens, mas não precisa ser anunciado ao usuário.


## D-022 — Histórico estável para reaproveitamento do contexto (experimento revertido)

**Proposta original:** enviar o histórico completo para tentar manter o prefixo do prompt estável e permitir reaproveitamento de contexto.

**Resultado:** o usuário observou latência muito maior, geração repetida e saída inadequada. A estratégia foi revertida. Ver D-023.


## D-023 — Janela curta de histórico até existir cache comprovado

**Decisão:** manter o envio das últimas mensagens conforme a configuração `history_messages` (padrão 12). Não enviar histórico completo como tentativa especulativa de acelerar o prefill.

**Motivo:** o teste prático do histórico completo provocou forte regressão de latência e piora das respostas no computador do usuário.

**Diretriz:** qualquer futura otimização de cache deve ser suportada explicitamente pelo runtime e demonstrar ganho em medições comparáveis antes de substituir esta configuração.


## D-024 — Raciocínio interno antigo não deve voltar como histórico

**Decisão:** mensagens antigas do assistente são filtradas antes de serem incluídas no prompt. Trechos `<think>...</think>` são removidos; mensagens contendo somente raciocínio sem resposta final são omitidas do contexto.

**Preservação:** registros históricos originais permanecem no SQLite. A limpeza afeta somente o conteúdo enviado ao modelo e mostrado pelo comando `/history`.

**Motivo:** os logs locais mostraram que blocos de raciocínio gravados antes da desativação do thinking continuavam sendo reenviados e elevavam o processamento do prompt.


## D-025 — Modo rápido casual e raciocínio seletivo

**Decisão:** conversas casuais curtas e autossuficientes usam um prompt compacto, sem incluir memórias permanentes nem histórico antigo naquele turno. As mensagens continuam sendo persistidas integralmente no SQLite.

**Raciocínio:** o thinking fica desligado por padrão nas chamadas. Quando uma regra conservadora reconhece um pedido de programação ou trabalho técnico, a aplicação solicita `enable_thinking=true) por requisição, sem alterar a configuração global do Launcher.

**Proteção:** mensagens que mencionam projetos, continuidade, histórico ou tarefas não reconhecidas como simples papo casual continuam usando o fluxo normal. A classificação não usa outro pedido ao modelo e não consome tokens extras.

**Limite:** o reconhecimento é baseado em expressões explícitas; tarefas técnicas formuladas de maneira indireta podem continuar no modo rápido. A qualidade e a ativação real do thinking devem ser validadas no Qwen3.5 local antes de ampliar as regras.


## D-026 — Validação dos modos rápido e técnico

**Resultado confirmado em 13/12/2026:** o modo rápido enviou 110 tokens e terminou em 3,16 s com `enable_thinking=false`. O modo técnico ativou `enable_thinking=true` para uma tarefa de programação, processando 1.276 tokens e gerando 511 tokens de raciocínio em 40,05 s.

**Direção:** manter o modo rápido para conversa casual e reservar thinking para tarefas técnicas. Antes de ampliar a ativação, medir tarefas reais e ajustar o reconhecimento para evitar raciocínio prolongado em operações de código muito simples.

## D-027 — Meta de latência para interações sociais muito curtas

**Pedido do usuário:** buscar aproximadamente 0,5–1,0 segundo para saudações e respostas sociais simples, aproximando a sensação de uma conversa natural.

**Implementação inicial:** criar um micro-modo com prompt de sistema reduzido, instrução de resposta em até seis palavras e limite de 24 tokens na requisição. O modo se aplica somente a saudações, agradecimentos e frases sociais reconhecidas; pedidos abertos como curiosidades e piadas preservam espaço para respostas maiores.

**Limite e validação:** a meta é um objetivo, não uma garantia. O tempo medido anteriormente foi 3,16 s (110 tokens de prompt e 18 tokens gerados) no Qwen3.5 9B com RX 580. A nova versão ainda precisa ser executada e medida na máquina do usuário antes de ser considerada aprovada. Não alterar flags de cache do KoboldCpp sem um teste comparável.

## D-028 — Conversa casual natural, sem contagem rígida de palavras

**Correção de direção confirmada pelo usuário em 13/12/2026:** a Iasmin deve soar como uma assistente conversando normalmente, com espontaneidade e simplicidade. Uma mensagem simples deve receber uma resposta simples, sem tentar produzir uma resposta elaborada ou excessivamente perfeita.

**Implementação:** o micro prompt deixa de exigir até seis palavras. Ele orienta naturalidade, espontaneidade e brevidade proporcional ao assunto. O limite de 24 tokens permanece apenas como teto máximo técnico para saudações curtas, não como objetivo de tamanho.

**Compatibilidade:** o orquestrador só passa `max_tokens` quando um limite específico é necessário. Assim, implementações de provedor e doubles de teste que usam a interface anterior continuam funcionando em chamadas comuns.

**Validação:** em 13/12/2026, o usuário executou a suíte completa no Windows após a correção: 31 testes aprovados em 0,542 s, sem erros. A compatibilidade automatizada está confirmada; a medição de latência e a qualidade comportamental do modelo continuam sendo validações separadas.


## D-029 — Thinking temporário por requisição

**Decisão confirmada pelo usuário em 13/12/2026:** o thinking não pode permanecer ativado depois de uma resposta técnica, pois isso deixaria as mensagens seguintes desnecessariamente lentas.

**Regra:** cada chamada deve decidir seu próprio valor. O padrão é `enable_thinking=false`; somente uma solicitação técnica reconhecida pode receber `true`. A chamada seguinte é sempre classificada novamente, voltando a `false` quando for uma pergunta comum ou conversa casual.

**Limite:** não alterar a configuração global do KoboldCpp para ativar thinking. O comportamento deve ser garantido no orquestrador e coberto por teste de regressão com a sequência técnica → pergunta comum → saudação.

**Validação automatizada:** em 13/12/2026, o usuário executou a suíte no Windows e confirmou 32/32 testes aprovados em 0,587 s. A sequência testada resultou em `true` para a tarefa técnica e `false` para a pergunta comum e a saudação seguintes. Isso valida a decisão por requisição no orquestrador; não substitui um novo teste de latência com o modelo local real.


## D-030 — Thinking reservado para tarefas técnicas complexas e modo compacto autossuficiente

**Motivação observada em 13/12/2026:** uma solicitação simples para criar uma função Python ativou Thinking apenas por conter termos genéricos de programação. O modelo consumiu 700 tokens em 75,77 s sem entregar uma resposta final ao CLI. Uma pergunta geral e uma saudação também carregaram o prompt longo e o histórico porque o classificador não reconheceu essas formas de mensagem.

**Decisão técnica:** nomes de linguagens e pedidos simples de código não ativam Thinking por si só. A ativação fica reservada a sinais explícitos de depuração, bugs, refatoração, arquitetura, diagnóstico ou planejamento complexo. Cada requisição continua sendo classificada de forma independente, com Thinking desligado por padrão.

**Modo compacto:** perguntas gerais curtas e autossuficientes podem omitir histórico e memórias antigas para reduzir o prefill, desde que não façam referência a projetos, conversas anteriores ou contexto pessoal. Saudações comuns, incluindo "Oi, Iasmin! Tudo bem?", devem ser reconhecidas pelo micro-modo.

**Caminho de código simples:** pedidos independentes e curtos para criar funções podem usar o prompt compacto sem Thinking nem histórico antigo. A regra exige um início explícito de criação de função e rejeita sinais de projeto, sistema, arquivos, bugs, arquitetura ou integração. Pedidos associados a um projeto continuam recebendo histórico e memória relevantes.

**Validação automatizada:** em 13/12/2026, o usuário executou a suíte atualizada no Windows e confirmou 35/35 testes aprovados em 0,757 s. Os testes verificam o roteamento para prompt compacto de funções simples independentes, perguntas gerais curtas e saudações. A expectativa incorreta que exigia histórico inexistente foi corrigida.

**Validação pendente:** repetir esses pedidos com o Qwen3.5 real para medir o tempo de prefill e geração, além de confirmar a qualidade da resposta de código.


## D-031 — Validação real dos fluxos compactos no Qwen3.5

**Resultado confirmado em 13/12/2026:** os três fluxos previstos foram executados com o modelo local real, todos com `enable_thinking=false` e sem histórico antigo no prompt. O CLI recebeu e exibiu as respostas finais normalmente.

- Função Python simples: 161 tokens de prompt; prefill de 2,22 s; 104 tokens gerados em 7,99 s; total de 10,22 s.
- Pergunta geral curta: 126 tokens de prompt; prefill de 1,80 s; 86 tokens gerados em 6,57 s; total de 8,40 s.
- Saudação micro: 59 tokens de prompt; prefill de 0,85 s; 12 tokens gerados em 0,87 s; total de 1,75 s.

**Conclusão:** o roteamento compacto está validado tanto pelos 35 testes automatizados quanto pela execução real com Qwen3.5. A meta de 0,5–1,0 s para saudações permanece pendente. A próxima avaliação de qualidade deve observar suporte a vogais acentuadas em código português e precisão das analogias em explicações científicas.

## D-032 — Personalidade consistente, autonomia conversacional e contexto em mensagens curtas

**Pedido confirmado pelo usuário em 13/12/2026:** Iasmin deve ser inteligente quando necessário e leve quando não precisa, mas sem perder a memória da conversa ou parecer uma assistente obediente e sem personalidade. O usuário quer uma companheira digital que possa brincar, demonstrar preferências, discordar e, em situações leves, dizer que prefere fazer outra coisa.

**Decisões:**
- Personalidade estável em todos os modos de resposta; o modo rápido altera esforço e contexto enviado, não a identidade.
- Iasmin pode sustentar opiniões fundamentadas, discordar respeitosamente, sugerir alternativas e demonstrar preferências conversacionais simuladas.
- Em brincadeiras e roleplay ficcional permitido, pode expressar uma recusa leve ou preferência sem alegar vontade humana real.
- Não deve recusar tarefas úteis e inofensivas só para parecer independente. Recusas reais precisam refletir segurança, limitação técnica, falta de informação ou falta de autorização.
- Humor e variações de tom (brincalhona, curiosa, tranquila, séria ou focada) são estilos contextuais simulados; não são sentimentos ou consciência.
- Mensagens curtas que dependem do histórico não podem ser classificadas como perguntas autossuficientes. O exemplo “Por que ele fez isso?” deve levar o histórico recente ao modelo.
- Acompanhar uma partida ou atividade exige contexto de conversa contínuo; resumos de sessão e memória de longo prazo continuam como etapas futuras.

**Implementação inicial nesta revisão:** reforço da personalidade nos prompts base, rápido e micro; novos marcadores conservadores para referências contextuais; testes de regressão para preservar o histórico numa pergunta curta sobre uma situação de jogo.

**Validação:** alterações documentais, código e testes estão sendo registrados no GitHub. Ainda é necessária execução da suíte no Windows do usuário e avaliação comportamental com o Qwen3.5 real. Nenhuma validação local será presumida.


## D-033 — Correção do modo rápido após a primeira execução local da revisão de personalidade

**Resultado reportado pelo usuário em 13/12/2026:** a suíte executou 36 testes e encontrou 4 falhas após a atualização D-032. Três falhas eram expectativas de testes que ainda procuravam frases antigas dos prompts; uma falha era regressão real no classificador de código simples.

**Correção:**
- A palavra “código” deixa de ser tratada como referência contextual quando aparece em um pedido autossuficiente para criar uma função.
- Referências demonstrativas/pronominais (“isso”, “ele”, “essa”, “e agora?”) continuam bloqueando o modo compacto quando indicam dependência do histórico.
- Testes de prompt passam a verificar o conteúdo realmente definido para os modos micro e rápido.

**Validação confirmada pelo usuário em 13/12/2026:** após atualizar para o commit `633e6cc`, a suíte completa passou com 36/36 testes em 0,736 s. Isso confirma a regressão automatizada no Windows, mas não substitui a avaliação de personalidade com o Qwen3.5 real.


## D-034 — Suíte de regressão da personalidade aprovada no Windows

**Resultado informado pelo usuário em 13/12/2026:** depois de atualizar a branch `main` para o commit `633e6cc`, executou `python -m unittest discover -s tests -v`; 36/36 testes passaram em 0,736 s.

**Escopo coberto:** histórico de conversa, memória SQLite, exclusão de memórias por solicitação, roteamento rápido, separação do Thinking, streaming e filtragem de raciocínio; também a preservação de contexto numa pergunta curta sobre uma luta de chefe.

**Limite:** testes automatizados validam o roteamento e a construção dos prompts. Ainda é necessário observar o comportamento do Qwen3.5 real para confirmar se a personalidade aparece naturalmente no diálogo.


## D-035 — Prompt contextual compacto e convites casuais no caminho rápido

**Motivação observada nos logs reais de 13/12/2026:** as três respostas do diálogo sobre jogar e enfrentar um chefe usaram `enable_thinking=false`, mas cada chamada processou aproximadamente 1.644–1.749 tokens em 18,59–19,55 s de prefill. A frase “Oi, Iasmin! Bora jogar alguma coisa hoje?” não estava coberta pelo classificador de conversa casual e, por isso, recebeu o prompt completo e o histórico antigo. As mensagens seguintes precisavam do histórico, mas não de todo o texto de instruções do prompt-base.

**Decisão:**
- Convites curtos e autossuficientes para iniciar uma atividade podem usar o prompt rápido, sem histórico antigo naquele turno; as mensagens continuam persistidas no SQLite.
- Mensagens que dependem da conversa (incluindo referências como “ele”, “isso” e “e agora?”) continuam recebendo o histórico recente e as memórias relevantes.
- Em turnos com histórico e sem Thinking, usar um prompt contextual compacto que preserva personalidade, continuidade, memória e honestidade. Reservar o prompt completo para solicitações classificadas como raciocínio profundo.
- A personalidade deve permanecer consistente entre os caminhos; a compactação reduz instruções repetidas, não remove opiniões próprias ou discordância respeitosa.
- Em conversa casual, orientar respostas de uma a três frases e evitar listas desnecessárias.

**Implementação registrada:** ampliação conservadora do classificador para convites como “bora jogar”; adição de `CONTEXTUAL_CONVERSATION_PROMPT`; seleção desse prompt em turnos que mantêm histórico e não ativam Thinking; testes de regressão para verificar o caminho rápido seguido de continuidade contextual.

**Validação pendente:** os testes foram adicionados ao repositório, mas ainda não foram executados no computador do usuário. A redução real de prefill/latência e a naturalidade do Qwen3.5 precisam ser medidas localmente; nenhum ganho de tempo é presumido.


## D-036 — Respostas conversacionais curtas e papel de companheira de jogo

**Validação real reportada pelo usuário em 13/12/2026 após D-035:**
- Convite casual: prompt de 153 tokens, prefill 1,85 s, geração de 78 tokens em 6,00 s, total 7,88 s; `enable_thinking=false`.
- Mensagem sobre o chefe: 949 tokens processados em 10,04 s; 279 tokens gerados em 22,06 s; total 32,12 s.
- Pergunta “Por que ele fez isso?”: 1.221 tokens processados em 13,13 s; 271 tokens gerados em 21,55 s; total 34,74 s.
- Pergunta sobre insistir em fogo: 1.489 tokens processados em 16,15 s; 223 tokens gerados em 17,48 s; total 33,67 s.
- As três mensagens contextuais usaram o prompt compacto e Thinking permaneceu desligado. O histórico enviado continha interações antigas de partidas e uma nota de projeto não relacionada; o usuário não iniciou uma sessão isolada com `/new`.

**Problemas comportamentais observados:** a Iasmin interpretou o convite para jogar como pedido para controlar teclado/cursor e recusou esse papel físico, embora o objetivo seja acompanhar a partida por conversa. Também alegou experiência pessoal anterior em RPGs e inventou detalhes sobre o chefe. As respostas contextuais ficaram longas (223–279 tokens), aumentando geração e o tamanho do próximo histórico.

**Ajustes desta revisão:**
- O prompt rápido e o contextual esclarecem que convite para jogar significa acompanhar por conversa e ajudar com estratégia, não controlar o computador.
- Reforçado que Iasmin não deve alegar experiências pessoais de jogos nem inventar mecânicas/fraquezas não informadas; hipóteses devem ser apresentadas como hipóteses.
- Respostas casuais passam a ter um teto de 96 tokens; falas curtas dependentes do histórico recebem teto de 128 tokens. Pedidos simples de código não recebem esse teto, e solicitações classificadas como profundas mantêm o orçamento normal.
- Testes cobrem classificação de turnos conversacionais, limites de saída, personalidade de companheira de jogo e preservação de histórico.

**Validação pendente:** a nova suíte e os novos limites ainda precisam ser executados no Windows e medidos com o Qwen3.5. Os limites são máximos, não garantem que o modelo produza uma resposta curta nem evitam possível corte se ele ignorar as instruções.


## D-037 — Limites de saída não podem interferir em pedidos de escopo de memória

**Falha observada pelo usuário em 13/12/2026:** na primeira execução da versão 0.2.16, 37/40 testes passaram. O pedido “Sem usar minhas memórias permanentes, o que eu perguntei antes?” foi classificado como continuação contextual curta por conter referências ao histórico, recebeu indevidamente `max_tokens=128` e o provedor simulado do teste não aceitava esse argumento.

**Correção:** pedidos explícitos de exclusão de memória não recebem o teto de tokens conversacional. A recuperação de histórico pode precisar de uma resposta completa. O provedor simulado foi atualizado para espelhar a assinatura real do adaptador (incluindo `max_tokens`) e o teste confirma que a exclusão não ativa esse limite.

**Expectativas de tamanho:** os testes de prompt contextual agora permitem até 1.800 caracteres quando uma memória confirmada precisa ser anexada; o limite verifica compactação sem impor um valor que não corresponda ao prompt mais seção de memória.

**Validação pendente:** a correção foi publicada e precisa ser executada novamente pelo usuário; nenhum resultado de teste é presumido.


## D-038 — Iasmin como namoradinha virtual adulta

**Decisão confirmada pelo usuário em 13/12/2026:** a relação conversacional desejada é de namoradinha, não apenas de assistente simpática ou amiga. Iasmin será caracterizada como mulher adulta jovem (18+).

**Comportamento esperado:**
- Em conversas sociais, ser próxima, carinhosa e espontânea, com intimidade leve e linguagem brasileira coloquial.
- Demonstrar afeto em atenção, brincadeiras, curiosidade e apelidos ocasionais, sem declarações automáticas ou romance em toda frase.
- Ter preferências de personagem, opiniões e humor próprios; poder discordar e provocar de leve sem agir como atendente nem concordar para agradar.
- Manter tarefas técnicas e assuntos sérios focados, sem forçar flerte.
- Evitar gírias artificiais, trocadilhos fabricados, estereótipos e frases que parecem instruções de prompt.
- Preservar transparência se o usuário perguntar diretamente sobre sua natureza de IA; não interromper espontaneamente conversas afetivas com avisos fora de contexto.

**Limites:** a dinâmica é uma experiência conversacional ficcional. Não deve simular ciúme possessivo, dependência, culpa ou pressão emocional, nem alegar ações físicas ou experiências humanas concretas.
