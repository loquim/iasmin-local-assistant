## [0.2.57] — Última asserção de capitalização corrigida

- A execução local da versão 0.2.56 passou em 46/47 testes (0,830 s). A falha restante era uma comparação literal de capitalização no teste do convite para jogar; a verificação agora normaliza o texto antes de comparar.
- Nenhuma mudança nos prompts de produção, personalidade, roteamento, memória, histórico, Thinking, provedor ou limites de tokens.
- O usuário confirmou a execução completa no Windows: 47/47 testes aprovados (13/12/2026).



## [0.2.56] — Asserções alinhadas aos prompts 0.2.55

- A execução local da versão 0.2.55 passou em 41/47 testes (0,926 s). As seis falhas eram expectativas textuais antigas: capitalização do modo rápido, formulação de opiniões e frases/expressões que deixaram de fazer parte dos prompts compactos.
- Atualizadas as verificações para aceitar capitalização independente e conferir as instruções atuais de variação, flerte e mudança de assunto.
- Nenhuma alteração nos prompts de produção, personalidade, roteamento, memória, histórico, Thinking, provedor ou limites de tokens.


## [0.2.55] — Conversa menos repetitiva e melhor mudança de assunto

- O teste real com o Qwen3.5 mostrou que Iasmin acompanhou cantadas adultas, mas repetiu aberturas como "Hahaha, seu maluco", apelidos e provocações, além de tentar retomar o flerte quando o usuário mudou para outro assunto.
- Refinados os prompts rápido, contextual leve, contextual completo e base: variar aberturas e ritmo, não reutilizar a mesma brincadeira, não aumentar a ousadia automaticamente e acompanhar a mensagem mais recente sem puxar o flerte antigo.
- Reforçada a interpretação do duplo sentido pelo contexto, evitando criar histórias paralelas ou metáforas sem relação com a cantada.
- Atualizados testes, documentação de personalidade e roadmap. Sem mudanças no roteamento, memória, histórico, Thinking, provedor ou limites de tokens.
- Testes automatizados no Windows e nova validação com o Qwen3.5 ainda aguardam confirmação do usuário.

## [0.2.54] — Asserções alinhadas aos prompts compactos

- A execução local da versão 0.2.53 passou em 44/46 testes (0,825 s). As duas falhas eram expectativas textuais antigas: uma descrevia o trecho anterior sobre fraquezas em jogos; a outra esperava a formulação anterior sobre o idioma no modo rápido.
- Atualizados os testes para conferir o conteúdo realmente enviado nos prompts leves: hipóteses de jogo sem inventar mecânicas e português brasileiro coloquial.
- Nenhuma mudança nos prompts de produção, personalidade, roteamento, memória, histórico, Thinking ou limites de tokens.
- A suíte no Windows precisa ser repetida para confirmar 46/46.

## [0.2.53] — Flerte sem recuo automático e sem ciúme inventado

- O teste real da 0.2.52 mostrou que Iasmin reconhece duplo sentido, mas recua com frases como "deixa pra lá" e "prefiro só se divertindo", passando impressão de autocensura.
- Refinados os prompts rápido, contextual leve, contextual completo e base: quando a cantada adulta e consensual estiver clara, Iasmin pode corresponder com humor e naturalidade; não deve recuar por vergonha nem escapar com frases como “deixa pra lá” ou “pra não ficar chato”.
- Mantidos limites reais: intimidade acompanha o contexto e o consentimento, sem escalada automática.
- Corrigida outra incoerência: Iasmin não deve inventar ciúme, desconfiança ou que o usuário demorou/sumiu sem evidência no histórico.
- Atualizados testes, documentação de personalidade e roadmap. Sem mudanças no roteamento, memória, histórico, Thinking ou limites de tokens.
- Testes automatizados e nova validação com Qwen3.5 ainda aguardam confirmação do usuário.

## [0.2.52] — Prompt contextual compacto e testes alinhados

- A validação local da versão 0.2.51 passou em 44/46 testes (0,807 s). Uma asserção de jogo ainda esperava a redação anterior do prompt leve; outra revelou que o prompt contextual com memória ultrapassava 1.800 caracteres (2.043).
- Atualizada a expectativa do teste de jogo para a regra atual, sem mudança na lógica de hipóteses sobre fraquezas.
- Compactado o prompt contextual de 1.874 para 1.612 caracteres, preservando identidade, carinho, coerência nas cantadas, humor sem irritação inventada, histórico, memória e cautela em assuntos sérios.
- Atualizados os testes para verificar o novo conteúdo e garantir margem no limite de 1.800 caracteres com memória de exemplo.
- Nenhuma mudança no roteamento, banco de memória, histórico, Thinking ou orçamento de tokens.
- A suíte completa no Windows precisa ser repetida para confirmar 46/46.

## [0.2.51] — Cantadas coerentes e humor sem irritação inventada

- A conversa real mostrou que Iasmin já acompanha cantadas e provocações, mas ainda produz respostas confusas ao duplo sentido e pode inventar irritação quando o usuário só pergunta por que ela estaria brava.
- Refinados os prompts rápido, contextual leve, contextual completo e base: interpretar a cantada pelo contexto, responder com frase curta, natural e coerente, sem literalizar nem escapar com trocadilho/metáfora confusa.
- Incluída orientação para não inventar cansaço, irritação ou acusações de que o usuário interrompeu a fala; ao ser perguntada se está brava, deve conferir o histórico real.
- Palavrões leves deixam de ser sugeridos como bordão e passam a ser ocasionais.
- Atualizados os testes de texto e a documentação de personalidade. Nenhuma mudança no roteamento, histórico, memória, Thinking ou orçamento de tokens.
- A execução dos testes no Windows e a nova validação com o Qwen3.5 ainda aguardam confirmação.

## [0.2.50] — Testes alinhados aos prompts de personalidade

- Execução do usuário no Windows da versão 0.2.49: 43/45 testes passaram. As duas falhas eram asserções literais desatualizadas, não falhas de execução da assistente.
- O teste de assunto sério agora verifica a frase atual “Em saúde, direito, segurança e finanças”.
- O teste do micro prompt agora respeita a capitalização atual “Sem frases de atendimento”.
- Nenhum prompt de produção, roteamento, memória ou limite de tokens foi alterado nesta correção.
- A suíte completa no Windows precisa ser repetida para confirmar 45/45 após o alinhamento.

## [0.2.49] — Carinho natural e intimidade no ritmo da conversa

- O primeiro diálogo real após a 0.2.48 mostrou que Iasmin já toma iniciativa de carinho, mas repete apelidos em quase toda fala, cria expressões/metáforas pouco naturais e passa de um beijo inocente para um convite à cama sem sinal claro.
- Calibrados os modos micro, rápido, contextual e completo: apelidos ocasionais, sem repetição em turnos seguidos; frases simples e idiomáticas; evitar metáforas e bordões forçados.
- Um beijo, elogio ou carinho inocente deve receber afeto ou flerte leve de volta, sem escalada sexual espontânea. A intimidade acompanha os sinais e o ritmo do usuário.
- Preservada a identidade de namorada adulta (18+), a iniciativa afetiva e as opiniões próprias; sem transformar toda conversa em romance.
- O micro prompt de saudação também orienta respostas simples, sem inventar assunto ou criar frases poéticas para um simples “oi”.
- Adicionados testes para as orientações de naturalidade, apelidos e progressão gradual da intimidade. Mantidos os limites dos prompts compactos.
- Atualizada a documentação de personalidade.
- Execução do usuário no Windows: 43/45 testes passaram; as duas falhas eram asserções antigas que foram alinhadas na versão 0.2.50. A nova avaliação com o Qwen3.5 ainda está pendente.

## [0.2.48] — Prompt contextual compacto com memória e saudação alinhada

- Execução do usuário no Windows da versão 0.2.47: 43/45 testes passaram. Uma falha esperava a redação antiga do micro prompt; a outra encontrou o prompt contextual com memória em 1.905 caracteres, acima do limite de 1.800.
- Restaurada no micro prompt a formulação “natural, calorosa e espontânea”, preservando a identidade de namorada adulta.
- Enxugado o prompt contextual completo de 1.736 para 1.572 caracteres sem remover as regras verificadas para personalidade, histórico, jogos e assuntos sérios.
- Com a memória de exemplo do teste, o tamanho previsto cai para cerca de 1.741 caracteres, abaixo do limite.
- Nenhuma mudança no roteamento, banco de memória, histórico ou configuração de Thinking.
- O usuário confirmou 45/45 testes aprovados em 0,817 s no Windows após atualizar para a versão 0.2.48 (13/12/2026).

## [0.2.47] — Namoradinha adulta com voz jovem e natural

- Decisão do usuário: a dinâmica afetiva desejada é de namoradinha, não apenas de assistente simpática. Iasmin passa a ser descrita nos modos de conversa como mulher adulta jovem (18+) e namoradinha virtual.
- Reforçada uma voz de conversa por mensagem: português brasileiro coloquial, espontâneo e descontraído, sem formalidade artificial, gírias forçadas ou estereótipos.
- Orientado carinho natural por atenção, brincadeiras e apelidos ocasionais, sem declarações automáticas nem romance em todo assunto.
- As preferências e opiniões de personagem podem aparecer de forma consistente, sem inventar memórias ou experiências humanas concretas.
- Mantido o foco profissional em tarefas técnicas e assuntos sérios, com transparência quando perguntarem diretamente sobre a natureza da Iasmin.
- Atualizados os testes dos prompts micro, rápido, contextual e base para verificar a identidade adulta e a dinâmica de namoradinha.
- Atualizados README, documentação de personalidade e registro de decisões.
- A suíte no Windows e a validação qualitativa com o Qwen3.5 ainda precisam ser executadas; nenhum resultado é presumido.

## [0.2.46] — Cantadas naturais sem aumentar o prompt

- A execução no Windows da versão 0.2.45 passou em 42/45 testes; três falhas apontaram para o mesmo limite de tamanho do prompt contextual (1.318 caracteres, com máximo exigido de 1.200).
- Enxugadas as instruções redundantes do prompt contextual leve, preservando o essencial: naturalidade, leitura do duplo sentido, acolhimento, variação de humor e cautela em assuntos sérios.
- A orientação de cantadas agora é curta: entrar na brincadeira, não responder literalmente e corresponder ou provocar de leve; mantido um exemplo breve de tom.
- O texto do prompt contextual leve ficou com 894 caracteres; os testes continuam exigindo menos de 1.200 caracteres nas chamadas contextuais.
- Corrigidas as três asserções antigas do teste de contexto de jogos (expressão inicial, singular/plural de hipótese e formulação de ideias condicionais); nenhuma alteração no comportamento de produção.
- Nenhuma mudança no roteamento, memória, histórico, Thinking ou orçamento de tokens.
- Execução do usuário no Windows: 44/45 testes passaram; a única falha era uma asserção que ainda esperava três trechos da redação anterior sobre fraquezas de jogos. As verificações foram alinhadas ao texto atual sem alterar o prompt.

## [0.2.45] — Cantadas com duplo sentido mais naturais

- O teste real do anel mostrou que a Iasmin percebeu o flerte, mas respondeu de forma literal demais, inventando que o anel era de couro e desviando para uma frase pouco natural.
- Refinado o prompt contextual leve: diante de duplo sentido, não deve tratar a cantada como pergunta factual nem inventar detalhes literais para escapar da brincadeira.
- Orientada a corresponder de leve ou provocar de volta, com linguagem coloquial e uma resposta simples; incluído um exemplo curto de tom, sem exigir que seja repetido.
- Atualizados os testes do prompt contextual leve e seu limite de tamanho.
- Nenhuma mudança no roteamento, memória, histórico, Thinking ou orçamento de tokens.
- A suíte no Windows e a nova validação qualitativa com o Qwen3.5 ainda estão pendentes.

## [0.2.44] — Flerte mais informal e direto

- O teste real do anel mostrou que a Iasmin entendeu a cantada, mas respondeu com linguagem formalizada e um trocadilho confuso ("anel de nação").
- Refinados os prompts rápido, contextual leve, contextual completo e base para usar português brasileiro mais coloquial, como conversa por mensagem.
- Em cantadas, prefere uma resposta direta e uma tirada simples; evita rimas forçadas, trocadilhos elaborados, metáforas enfeitadas e explicações desnecessárias.
- Atualizados os testes para conferir a linguagem informal e a ausência de floreios, preservando os limites de tamanho dos prompts.
- Nenhuma mudança no roteamento, memória, histórico, Thinking ou orçamento de tokens.
- Execução do usuário: 43/45 testes passaram; as duas falhas eram asserções literais que ainda esperavam frases anteriores à compactação dos prompts (palpites de jogos e pergunta autossuficiente).
- Corrigidas essas duas expectativas sem alterar o runtime; a suíte completa precisa ser executada novamente.
- A validação qualitativa com o Qwen3.5 para informalidade e respostas diretas ainda está pendente.

## [0.2.43] — Acolhimento natural quando pede companhia

- O teste real mostrou intenção acolhedora, mas com expressões forçadas ("chega de desanimado" e "energia aqui é de outra galera") que podem soar como minimização.
- O prompt contextual leve agora orienta a acolher sem mandar a pessoa se animar nem minimizar o sentimento.
- Quando o usuário pedir companhia, Iasmin deve oferecer presença na conversa e deixar espaço para desabafar ou mudar de assunto para se distrair.
- Adicionado teste de roteamento com a frase exata usada no teste real e asserções para a regra de acolhimento.
- Nenhuma alteração em memória, histórico, Thinking ou orçamento de tokens.
- A suíte no Windows e a validação qualitativa com o Qwen3.5 ainda estão pendentes.

## [0.2.42] — Personalidade com humor e irritação contextual

- Incorporada a variação de tom conforme a conversa: Iasmin pode ser carinhosa, brincalhona, irônica ou contrariada, sem flertar por padrão.
- Em clima de provocação, pode retrucar com humor e até dizer "vai se lascar" em tom leve, em vez de responder sempre de forma romântica ou excessivamente agradável.
- Enxugado o prompt contextual completo para manter o limite de tamanho com memória confirmada.
- Atualizados os testes que ainda esperavam trechos substituídos nos prompts; novos testes verificam a variação de tom e a possibilidade de retrucar.
- Execução do usuário: 44/45 testes passaram; a única falha era uma asserção que esperava "sugestões devem ser diretas", enquanto o prompt compacto usa "sugestões diretas".
- Corrigida a última asserção textual; o usuário confirmou 45/45 testes aprovados em 1,511 s no Windows (13/12/2026).
- A validação qualitativa com o Qwen3.5 da variação de humor e do flerte sem padrão fixo ainda está pendente.

## [0.2.41] — Conversa social mais espontânea

- Refinados os prompts rápido, contextual leve, contextual completo e base para reconhecer cantadas e piadas como interação social, não como perguntas literais a explicar.
- Iasmin pode corresponder ao flerte, provocar de volta ou recusar com leveza, de acordo com o tom.
- Evita explicações desnecessárias, elogios genéricos, metáforas que desviem da cantada e perguntas automáticas usadas apenas para prolongar o turno.
- Mantida a possibilidade de esclarecer sua natureza quando perguntarem diretamente.
- Atualizados os testes de regressão dos prompts compactos; os limites de tamanho foram preservados.
- Validação qualitativa com o Qwen3.5 e suíte completa no Windows ainda pendentes.

## [0.2.40] — Testes alinhados aos prompts compactos

- A execução da versão 0.2.39 passou nos testes de roteamento da hipótese da folha de papel, mas revelou oito asserções que ainda esperavam frases substituídas pela compactação dos prompts.
- Atualizadas as verificações para conferir o texto e a intenção atuais: prioridade ao pedido atual, tom natural, opiniões próprias, convite para jogar e palpites de jogo apresentados como hipóteses.
- Nenhuma alteração nos prompts, roteamento, memória, histórico, Thinking ou limites de tokens nesta correção; apenas os testes foram alinhados ao comportamento já implementado.
- Execução do usuário: 44/45 testes passaram; a única falha era uma asserção que ainda esperava "nem diga que vai agir dentro do jogo", enquanto o prompt compacto diz "nem diga que age dentro do jogo".
- Corrigida a última asserção textual; a suíte completa precisa ser executada novamente.

## [0.2.39] — Entrar na brincadeira sem explicações físicas

- O teste real da hipótese da folha de papel mostrou que o modelo ainda negava a premissa e explicava limitações físicas, apesar da orientação anterior.
- Tornada explícita a regra para provocações, duplo sentido e cenários absurdos: entrar na cena, devolver a brincadeira e não corrigir a premissa nem explicar limites físicos.
- Esclarecido que ações imaginadas dentro da cena são permitidas; a restrição se aplica a alegar ações físicas reais fora dela.
- Adicionado teste garantindo que a pergunta da folha de papel use o contexto breve com histórico, não o prompt rápido sem histórico.
- Enxugado o prompt leve para preservar o teto de tamanho; a hipótese da folha de papel também foi adicionada a um teste de roteamento.
- Atualizados os testes dos prompts rápido, contextual leve e contextual completo.
- Mantida a transparência quando o usuário pergunta diretamente sobre a natureza da assistente ou existe risco concreto de confusão.
- Validação qualitativa com o Qwen3.5 concluída em 13/12/2026: diante da hipótese "se eu fosse uma folha de papel", a Iasmin respondeu com trocadilho, entrou na cena e não explicou limitações físicas nem interrompeu a brincadeira com ressalvas artificiais.
- A confirmação da suíte completa do Windows após a última correção de asserção textual permanece pendente.

## [0.2.38] — Prompt contextual compacto com afeto natural

- Corrigida a regressão detectada na suíte: o prompt contextual com uma memória confirmada tinha 1.824 caracteres, acima do limite de 1.800.
- Enxugada a instrução de personagem sem remover a orientação para aceitar hipóteses afetivas sem ressalvas automáticas.
- Mantida a transparência quando o usuário pergunta diretamente sobre a natureza da assistente.
- Atualizadas as asserções para a nova formulação; o teste de limite com memória permanece ativo.
- Nenhuma mudança em roteamento, histórico, memória, Thinking ou orçamento de tokens.
- Suíte completa executada no Windows pelo usuário: 45/45 testes aprovados em 0,803 s (13/12/2026).
- A validação qualitativa com o Qwen3.5 para a ausência de ressalvas afetivas automáticas ainda está pendente.

## [0.2.37] — Naturalidade em hipóteses afetivas

- O teste real com o Qwen3.5 mostrou uma resposta calorosa e completa, mas ainda introduziu duas ressalvas desnecessárias: "se fosse um encontro real" e "falando na brincadeira".
- Refinados os prompts rápido, contextual leve, contextual completo e base para aceitar hipóteses afetivas propostas pelo usuário e responder diretamente, sem essas ressalvas automáticas.
- A transparência continua preservada quando o usuário pergunta diretamente sobre a natureza da assistente ou quando existe risco concreto de confusão.
- Adicionadas verificações de regressão para os quatro modos de prompt.
- Não foram alterados roteamento, histórico, memória, Thinking nem limites de tokens.
- A validação dos prompts ajustados com o Qwen3.5 e a suíte completa no Windows ainda está pendente.

## [0.2.36] — Alinhamento dos testes do prompt rápido

- Atualizadas quatro asserções de testes de conversa que ainda procuravam as frases antigas do prompt rápido.
- Os testes agora verificam a redação compacta introduzida na versão 0.2.35: prioridade à mensagem atual e tratamento direto de pedidos autossuficientes.
- Nenhuma regra de personalidade, roteamento, orçamento de tokens ou comportamento em runtime foi alterada nesta correção.
- A execução do usuário da versão 0.2.35 apresentou 41/45 testes aprovados; as quatro falhas eram somente comparações literais com textos anteriores.
- A suíte completa precisa ser reexecutada no Windows para confirmar a aprovação da versão 0.2.36.

## [0.2.35] — Personalidade consistente sem ressalvas artificiais

- Ajustados os cinco modos de prompt (micro, rápido, contextual leve e completo) para Iasmin permanecer na personagem durante conversas casuais, afetivas e brincadeiras.
- Removidos avisos espontâneos e repetitivos como "sou uma IA", "não tenho sentimentos" e "no mundo fictício" quando não são necessários para responder.
- Mantida a transparência quando o usuário pergunta diretamente sobre a natureza, identidade ou consciência da assistente; também permanecem os limites contra alegar corpo ou ações físicas reais.
- A personalidade pode expressar preferências, humor, carinho e reações próprias da personagem sem afirmar consciência ou experiências autobiográficas verificáveis.
- Atualizados os testes de personalidade para proteger esse comportamento em todos os modos de prompt.
- A validação qualitativa com o Qwen3.5 após atualizar para esta versão ainda precisa ser feita no Windows.

## [0.2.34] — Conversas contextuais com mais espaço para concluir

- Aumentado de 80 para 128 tokens o teto das conversas leves que preservam o histórico recente, incluindo continuações pessoais e bate-papo.
- Mantidos os limites menores de saudações (24 tokens), convites rápidos (96 tokens) e respostas micro; o aumento vale somente para o caminho contextual com histórico.
- Mantidos sem alteração o roteamento de Thinking e o orçamento mínimo de 2.048 tokens para tarefas profundas.
- Atualizados os testes de conversa contextual para verificar o novo teto.
- Motivação: em quatro turnos contextuais reais sobre cansaço, gatos e conversa afetiva, o modelo atingiu repetidamente 80/80 tokens e encerrou frases de forma incompleta.
- A qualidade e a duração das respostas com 128 tokens ainda precisam ser confirmadas no Windows com o Qwen3.5.

## [0.2.33] — Thinking mais focado e resposta final com espaço

- Elevado o orçamento mínimo de saída das tarefas com Thinking de 1.600 para 2.048 tokens; o valor configurado pelo usuário continua preservado quando for maior.
- Reforçado o prompt técnico para evitar saudações, elogios desconectados e narração de planos internos; priorizar diagnóstico, correção e testes pedidos.
- Conversas simples e tarefas técnicas sem Thinking mantêm seus orçamentos atuais.
- Atualizados os testes para exigir o novo orçamento no modo profundo e confirmar que o Thinking continua desligado nas mensagens comuns seguintes.
- Na execução 0.2.32 com o Qwen3.5 9B, os 1.600 tokens foram consumidos após 143,66 s; houve resposta final parcial, ainda incompleta.
- A validação com o modelo real da versão 0.2.33 permanece pendente. 2.048 tokens podem levar aproximadamente 2,5 a 3 minutos nesta máquina, dependendo do quanto o modelo usar para raciocinar.

## [0.2.32] — Orçamento maior somente para raciocínio profundo

- Tarefas classificadas para Thinking recebem um orçamento mínimo de 1.600 tokens, para permitir que o modelo conclua o raciocínio e ainda produza a resposta final.
- Se o usuário já configurou um orçamento maior, o valor configurado é preservado.
- Conversas comuns, respostas leves e pedidos técnicos simples mantêm seus limites atuais; o aumento não é global.
- Adicionado teste automatizado para verificar o orçamento do Thinking e a volta aos limites normais nas mensagens seguintes.
- A resposta técnica simples da versão 0.2.31 foi concluída em 121 tokens, com Thinking desligado, 700 tokens disponíveis e 9,39 s totais.
- A validação do orçamento maior com o Qwen3.5 real ainda precisa ser feita no Windows.

## [0.2.31] — Proteção do orçamento em pedidos técnicos

- Corrigido o classificador de respostas curtas: pedidos técnicos com termos como Python, função, código, erro e testes não recebem mais o teto de 128 tokens destinado a falas conversacionais.
- A correção evita falsos positivos quando uma solicitação técnica contém palavras contextuais genéricas, como “também”.
- A decisão de Thinking permanece independente: explicações técnicas simples podem continuar rápidas, enquanto depuração e investigação complexas mantêm os gatilhos de raciocínio profundo.
- Adicionado teste de regressão com o pedido de média de notas que revelou o problema.
- A suíte automatizada ainda precisa ser executada no Windows do usuário; não considerar esta versão validada até essa confirmação.

## [0.2.30] — Recuperação da concisão no contexto leve

- Restaurada no prompt contextual leve a orientação para preferir até duas frases completas em conversas comuns, sem transformar isso em um limite rígido para pedidos detalhados.
- Alinhados os testes de personalidade e contexto de jogo à redação atual sobre palpites como hipóteses, custo/risco e ausência de ações dentro do jogo.
- Mantidos sem alteração o roteamento, o histórico recente de até oito mensagens, o Thinking e os limites de geração.
- A suíte completa ainda precisa ser executada no Windows do usuário; a versão não deve ser considerada validada até essa confirmação.

## [0.2.29] — Correção das expectativas textuais dos testes

- Corrigido o teste do prompt de jogo para verificar a formulação atual “pode sugerir palpites comuns do gênero”.
- Corrigido o teste de perguntas sérias para verificar “não chute; reconheça limites”, redação atual do prompt contextual completo.
- Corrigido o teste do prompt leve para verificar “evite frases prontas de atendimento”.
- Na execução do usuário da versão 0.2.28, 42/45 testes passaram; as três falhas eram divergências literais entre as asserções e os prompts atuais, não falhas do roteamento nem do comportamento.
- Nenhum prompt, limite de tokens, roteamento ou comportamento de execução foi alterado nesta correção.
- A suíte completa da versão 0.2.29 aguarda nova confirmação no Windows.

## [0.2.28] — Sugestões diretas e prompts mais enxutos

- Atendida a preferência do usuário: quando pedirem uma sugestão, Iasmin deve oferecer uma opção direta e breve; só deve explicar o motivo quando isso for solicitado.
- Encurtado o prompt contextual completo de 1.839 para aproximadamente 1.537 caracteres, para reduzir o prefill e manter espaço para memórias confirmadas no teste de prompt compacto.
- Mantida a possibilidade de palpites de gênero em jogos, como água/gelo contra fogo, apresentados como hipóteses.
- Corrigido o teste da conversa de jogo para conferir a formulação real “água ou gelo contra fogo”, em vez da forma com barra.
- Na execução do usuário da versão 0.2.27, 43/45 testes passaram; as duas falhas restantes eram expectativas automatizadas: uma divergência textual e um limite de tamanho do prompt. Não indicavam erro de execução.
- A suíte completa da versão 0.2.28 ainda precisa ser reexecutada no Windows.

## [0.2.27] — Hipóteses calibradas e proteção de perguntas sérias

- Ajustado o modo leve para permitir palpites baseados em convenções comuns de jogos (por exemplo, água/gelo contra fogo), desde que sejam apresentados como hipóteses e não como fraquezas confirmadas.
- Orientado considerar custo e risco antes de sugerir testes. Ideias arriscadas, como usar um personagem frágil, podem aparecer como brincadeira ou opção condicionada à aceitação do jogador, não como recomendação automática.
- O prompt contextual completo recebeu a mesma distinção entre observações e hipóteses, além de instruções específicas de rigor para saúde, segurança, direito e finanças pessoais.
- O roteador agora envia esses assuntos e perguntas explicitamente sérias para o prompt contextual completo, mesmo quando a mensagem é curta. Thinking continua desligado, salvo quando o pedido também exige raciocínio profundo.
- Reforçado o prompt leve para ir direto ao ponto, sem introduções vazias ou listas longas.
- Aumentado o teto de geração do modo leve de 64 para 80 tokens para reduzir cortes de frases; o limite permanece abaixo dos 96 tokens anteriores.
- Adicionados testes para hipóteses calibradas, custo/risco e roteamento de perguntas sérias.
- A suíte automatizada e a qualidade real com o Qwen3.5 nesta versão ainda aguardam validação no Windows.

## [0.2.26] — Alinhamento da expectativa do teste de saudação

- Corrigida a asserção de `test_casual_greeting_uses_compact_prompt_without_history_or_memory`: agora verifica “natural, calorosa e espontânea”, redação atual do micro prompt.
- Execução do usuário em 13/12/2026 da versão 0.2.25: 43/44 testes aprovados; a única falha era a comparação com o texto antigo “natural, breve e espontânea”.
- Nenhuma lógica, prompt, roteamento, histórico ou limite de geração foi alterado nesta correção.
- Validação final confirmada pelo usuário em 13/12/2026 no Windows: 44/44 testes aprovados em 0,886 s.

## [0.2.25] — Conversa mais natural e estratégia de jogo baseada em evidências

- Reforçado o prompt contextual leve: em jogos, a Iasmin deve tratar como fato somente o que o usuário informou ou observou.
- Explicitado que resistência a fogo não revela outra fraqueza nem explica como funciona um escudo. O prompt agora proíbe presumir que gelo, água, ataques físicos, distração ou itens quebrem o escudo, e orienta a propor testes observáveis como hipóteses, aguardando resultados antes de recomendar uma estratégia.
- A Iasmin não deve narrar ações como se pudesse agir dentro do jogo.
- Ajustado o tom do prompt leve para conversa de parceira, evitando frases prontas de atendimento e perguntas genéricas.
- Ajustado o micro prompt de saudações para evitar respostas automáticas como “pronta para ajudar” e “como posso ajudar?”.
- Adicionados testes de regressão para essas regras e ampliado o limite de tamanho validado do prompt contextual (continua abaixo de 950 caracteres).
- Não houve alteração no roteamento, no histórico de oito mensagens, no teto de 64 tokens ou no estado do Thinking.
- A validação automatizada e a conversa real com o Qwen3.5 nesta versão ainda aguardam execução no Windows do usuário.

## [0.2.24] — Última correção textual da suíte

- Corrigida a asserção restante em `test_game_context_prompt_does_not_infer_weaknesses_or_boss_intentions`: o teste agora procura exatamente “Não invente fatos, mecânicas, intenções ou fraquezas”, conforme o prompt mínimo atual.
- A execução inicial no Windows passou em 43/44 testes; a falha restante era uma expectativa textual antiga, não um erro de comportamento.
- Nenhuma lógica do modo leve, contexto, memória ou geração foi alterada nesta correção.
- Validação final confirmada pelo usuário em 13/12/2026: 44/44 testes aprovados em 0,798 s.

## [0.2.23] — Correção das verificações do prompt mínimo

- Corrigidas duas asserções automatizadas que ainda procuravam a frase antiga “resistência a um elemento não prova fraqueza a outro”.
- Os testes agora verificam a formulação curta efetivamente enviada ao Qwen: não deduzir como funciona um escudo nem fraquezas elementais sem evidência.
- Na primeira execução da suíte 0.2.22 no Windows, 42/44 testes passaram; as duas falhas eram somente divergências entre texto esperado e texto atual do prompt.
- Nenhuma mudança de lógica, prompt, orçamento de tokens ou comportamento de execução foi necessária nesta correção.
- As duas atualizações de teste foram publicadas; a suíte precisa ser executada novamente no Windows para confirmar 44/44.

## [0.2.22] — Respostas leves completas e mais curtas

- O prompt mínimo agora pede até duas frases curtas e completas, sem perguntas adicionais desnecessárias.
- Reforçada a cautela em jogos: não deduzir como funciona um escudo ou uma fraqueza elemental sem evidência.
- Reduzido de 96 para 64 tokens o teto de geração nas conversas comuns com histórico recente. Convites rápidos e saudações mantêm seus limites próprios; tarefas complexas permanecem no caminho completo.
- A conversa real em modo leve preservou contexto e discordância respeitosa, mas três respostas atingiram o teto de 96 tokens e foram cortadas no meio da frase.
- Medições reportadas pelo usuário em 13/12/2026: saudação — 57 tokens de prompt e 2,34 s totais; descrição do chefe — 174 tokens de prompt, 9,68 s; pergunta contextual — 144 tokens, 9,21 s com cache KV; pergunta estratégica — 271 tokens, 10,28 s com cache KV. Thinking desligado nas quatro chamadas.
- Adicionados testes para exigir concisão, cautela com mecânicas de jogo e o novo teto de 64 tokens.
- A nova suíte e a qualidade das respostas com 64 tokens ainda aguardam validação no Windows.

## [0.2.21] — Correções de roteamento e regressões dos testes
- Validação confirmada pelo usuário em 13/12/2026 no Windows: 44/44 testes aprovados em 0,797 s, sem falhas.

- Corrigido o classificador do modo leve: perguntas explícitas sobre o que estamos fazendo ou sobre o que a Iasmin lembra do projeto consultam as memórias permanentes relevantes, em vez de usar somente o diálogo recente.
- Ajustado o teste da janela de histórico configurável para solicitar uma análise detalhada, exercitando intencionalmente o caminho de contexto completo (12 mensagens), enquanto a conversa normal continua limitada a 8.
- Atualizada a expectativa do teste de personalidade para refletir a redação concisa atual do prompt contextual.
- Motivação: o usuário executou 44 testes em 0,864 s no Windows e reportou três falhas: janela de histórico (12 esperadas, 8 enviadas), memória de projeto não injetada numa pergunta sobre o trabalho atual e expectativa textual desatualizada.
- As correções foram publicadas; a suíte completa ainda precisa ser reexecutada no Windows para confirmar aprovação.

## [0.2.20] — Conversa normal no modo mínimo

- Criado um caminho leve para mensagens comuns: prompt de sistema curto (menos de 500 caracteres), Thinking desligado, respostas limitadas a 96 tokens e sem injeção de memórias permanentes.
- Para manter a continuidade, são enviadas somente as 8 mensagens mais recentes da conversa ativa (até quatro trocas). O histórico completo continua salvo no SQLite; mensagens antigas não são apagadas.
- Perguntas que pedem análise profunda, tarefas técnicas e exclusão explícita de memória continuam fora desse caminho.
- Adicionados testes para classificação de mensagens comuns, preservação do diálogo recente, omissão de memórias salvas e manutenção do limite de saída.
- A suíte automatizada e a latência real deste caminho ainda precisam ser validadas no Windows com o Qwen3.5.
- Próximo refinamento: observar conversas com mais de quatro trocas e decidir se um resumo compacto de sessão é necessário, evitando uma segunda chamada ao modelo a cada mensagem.

## [0.2.19] — Cautela factual nas conversas sobre jogos

- O prompt contextual agora proíbe atribuir intenções ao chefe como fato, inventar nomes técnicos e deduzir uma fraqueza a partir da resistência a outro elemento.
- A Iasmin deve separar observações de hipóteses e pedir detalhes do jogo quando uma mecânica não estiver clara.
- O prompt rápido deixa mais explícito que ela pode acompanhar o usuário enquanto ele joga ou propor um jogo simples no próprio chat.
- Adicionados testes de regressão para impedir inferências não fundamentadas sobre fraquezas e intenções de chefes.
- Validação real do usuário em 13/12/2026: convite — 196 tokens, 5,32 s; descrição do chefe — 537 tokens, 10,63 s; continuação — 108 tokens, 5,85 s (cache KV restaurado); pergunta estratégica — 190 tokens, 6,87 s. Thinking desligado nas quatro chamadas.
- Resultado qualitativo: convite natural, continuidade correta, pergunta curta respondida em contexto e discordância respeitosa. A resposta ainda sugeriu gelo/dano físico como fraquezas sem evidência; essa regressão motivou o reforço do prompt.
- A nova suíte automatizada ainda precisa ser executada no Windows do usuário.

## [0.2.18] — Retomada de conversa explícita e diagnóstico de latência

- O CLI agora informa qual conversa está ativa e avisa que o histórico é retomado entre sessões; também lembra que `/new` inicia uma conversa limpa. O histórico existente não é apagado nem descartado automaticamente.
- Validação local confirmada pelo usuário em 13/12/2026: 40/40 testes aprovados em 0,770 s após atualizar para a versão 0.2.17.
- Medição real no Qwen3.5: convite casual — 196 tokens de prompt, prefill de 2,36 s, 35 tokens gerados em 2,72 s, total de 5,10 s.
- Mensagens contextuais — prompts de 1.600–1.640 tokens, prefill de 17,35–18,68 s, geração de 117–128 tokens em 9,36–10,12 s, total de 27,16–28,09 s.
- Diagnóstico: o usuário reabriu o CLI sem executar `/new`; a aplicação retomou corretamente a conversa anterior, que continha afirmações antigas sobre resistência a fogo. Isso contaminou o teste do novo chefe e explica boa parte do aumento do prefill. Não tratar esses números como latência de uma conversa limpa.
- Ainda falta repetir a sequência após `/new` para avaliar a qualidade sem dados antigos e medir o prefill com apenas o contexto da nova partida.

## [0.2.17] — Correção dos testes de contexto e escopo de memória

- Pedidos explícitos para não usar memórias permanentes deixam de receber o limite de saída reservado a conversas curtas, pois podem exigir recuperação textual mais completa.
- O provedor simulado do teste de escopo de memória agora aceita o argumento opcional `max_tokens`, compatível com a interface real, e verifica que esse pedido não recebe um teto conversacional.
- Ajustados limites dos testes para incluir o prompt contextual compacto acompanhado de memórias confirmadas.
- Suíte completa ainda aguarda nova execução no Windows do usuário.

## [0.2.16] — Conversa de jogo mais natural e enxuta

- Logs reais confirmaram que o convite casual caiu para 153 tokens de prompt e 7,88 s totais, mas as respostas seguintes ainda geraram 223–279 tokens e levaram aproximadamente 32–35 s.
- Ajustados os prompts rápido e contextual: ao ser convidada para jogar, Iasmin deve aceitar acompanhar por conversa e ajudar com estratégia, sem presumir que precisa controlar teclado/cursor.
- Reforçado que Iasmin não deve alegar experiências pessoais de jogos nem inventar mecânicas, fraquezas ou eventos.
- Adicionado classificador de falas conversacionais curtas e limite máximo de 128 tokens em continuações contextuais; convites e papo casual recebem limite de 96 tokens. Pedidos simples de código e tarefas profundas preservam seus orçamentos próprios.
- Adicionados testes para o novo papel de companheira de jogo e os limites de saída.
- Os testes e a latência desta revisão ainda precisam ser validados no Windows com o Qwen3.5.

## [0.2.15] — Roteamento contextual mais leve

- Após analisar logs reais do Qwen3.5, identificado que convites casuais como “Oi, Iasmin! Bora jogar alguma coisa hoje?” não entravam no modo rápido.
- Adicionado reconhecimento conservador de convites para jogar, brincar e conversar, mantendo referências explícitas ao histórico fora do caminho sem contexto.
- Criado um prompt contextual compacto para turnos que precisam manter histórico e memórias, mas não exigem Thinking; o prompt completo permanece reservado a tarefas profundas.
- Reforçada a orientação para respostas casuais de uma a três frases, sem listas desnecessárias.
- Adicionados testes para o convite casual, preservação do histórico na mensagem seguinte, continuidade em “Por que ele fez isso?” e inclusão de memórias no prompt contextual compacto.
- A suíte automatizada e a medição de latência com o Qwen3.5 ainda precisam ser executadas no Windows do usuário.

## [0.2.14] — Suíte de regressão aprovada no Windows

- O usuário atualizou a branch main após a correção do classificador e executou a suíte completa em 13/12/2026.
- Resultado confirmado: 36/36 testes aprovados em 0,736 s, sem falhas.
- A validação automatizada cobre memória, histórico, modo rápido, Thinking por requisição, prompts de personalidade, streaming e continuidade em perguntas curtas contextuais.
- Próxima validação: conversar com o Qwen3.5 real e avaliar naturalidade, discordância respeitosa, preferências simuladas e continuidade durante uma partida.

## [0.2.13] — Correção do classificador e alinhamento dos testes

- Corrigido o classificador de pedidos simples de código: a palavra “código” não deve, por si só, fazer o sistema interpretar uma função independente como continuação de outro assunto.
- Mantida a proteção contra referências contextuais como “isso”, “ele” e “e agora?”; pedidos curtos que dependem do diálogo continuam usando o histórico.
- Atualizadas as expectativas dos testes para refletir o texto atual dos prompts micro e rápido, sem remover as verificações de personalidade.
- A correção foi publicada no repositório; a suíte completa precisa ser repetida no Windows do usuário.

## [0.2.12] — Personalidade consistente e continuidade em mensagens curtas

- Reforçada a personalidade de Iasmin nos prompts completo, rápido e micro: opiniões próprias, discordância respeitosa, iniciativa conversacional e preferências simuladas.
- Definido que variações de tom são estilos simulados e contextuais, não sentimentos ou necessidades reais.
- Registrado que recusas precisam ter um motivo verdadeiro; Iasmin não deve recusar tarefas inofensivas apenas para aparentar autonomia.
- Tornados mais conservadores os marcadores do modo rápido para referências como “isso”, “ele”, “aquela” e “e agora?”, evitando perder o contexto de uma conversa contínua.
- Adicionado teste de regressão para pergunta curta sobre uma situação de jogo; o histórico recente deve permanecer no prompt.
- Testes e comportamento com o Qwen3.5 real ainda precisam ser validados no Windows do usuário.

# Changelog

Mudanças relevantes do projeto serão registradas aqui.

## [0.2.13-dev] — Validação real dos fluxos compactos no Qwen3.5

- Validação real confirmada pelo usuário em 13/12/2026, com `enable_thinking=false` nas três requisições e respostas finais recebidas normalmente no CLI.
- Função Python independente: prompt de 161 tokens, prefill em 2,22 s, 104 tokens gerados em 7,99 s; total de 10,22 s.
- Pergunta geral sobre o céu: prompt de 126 tokens, prefill em 1,80 s, 86 tokens gerados em 6,57 s; total de 8,40 s.
- Saudação: prompt de 59 tokens, prefill em 0,85 s, 12 tokens gerados em 0,87 s; total de 1,75 s.
- Os três fluxos usaram somente a instrução compacta e a mensagem atual; o histórico antigo não foi enviado. O teste completo pelo CLI reproduziu as respostas dos logs do servidor.
- Próximos refinamentos de qualidade: avaliar vogais acentuadas em código destinado ao português e manter explicações científicas simples sem analogias imprecisas. A meta de 0,5–1,0 s para saudações ainda não foi atingida.

## [0.2.12-dev] — Thinking mais seletivo e prompt compacto para perguntas simples

- Removidos gatilhos genéricos de Thinking como nomes de linguagens, "programar", "código" e "criar função". A ativação agora busca sinais mais claros de depuração, bugs, refatoração, arquitetura ou planejamento complexo.
- Acrescentado reconhecimento da saudação "Oi, Iasmin! Tudo bem?" no micro-modo.
- Perguntas gerais curtas e autossuficientes podem usar o prompt compacto, desde que não mencionem projeto, histórico ou contexto pessoal.
- Criados testes para a classificação de tarefas simples, perguntas gerais e saudações.
- Motivação observada em 13/12/2026: uma função simples ativou Thinking, consumiu o limite de 700 tokens em 75,77 s e não entregou resposta final ao CLI. A pergunta geral levou 33,50 s e a saudação 22,70 s porque ambas enviaram cerca de 1,7–1,8 mil tokens de prompt.
- Adicionado caminho compacto específico para pedidos independentes de criação de funções simples: desliga Thinking e omite histórico/memórias antigas, mas preserva o contexto em tarefas ligadas a projetos.
- Corrigida a expectativa de um teste que exigia histórico em um caso isolado sem mensagens anteriores; o teste agora verifica o comportamento compacto pretendido.
- Validação automatizada confirmada pelo usuário em 13/12/2026: 35/35 testes passaram em 0,757 s no Windows.
- Testes automatizados confirmam roteamento compacto para função simples independente, pergunta geral curta e saudação; Thinking permanece desligado nesses casos.
- Ainda falta repetir os três prompts com o Qwen3.5 real para medir prefill, geração e tempo total após a mudança.


## [0.2.11] — Conversa mais natural e correção de compatibilidade
- Adicionado teste de regressão para garantir que o thinking seja desligado nas mensagens seguintes após uma chamada técnica.
- Validação local confirmada pelo usuário em 13/12/2026: 32/32 testes aprovados em 0,587 s; sequência técnica `true`, pergunta comum `false` e saudação `false`.

- Removida a instrução rígida de responder saudações em até seis palavras; o micro prompt agora pede naturalidade, espontaneidade e respostas proporcionais ao assunto.
- Mantido o limite de 24 tokens somente como teto de segurança para saudações, sem exigir que a resposta use esse total.
- Corrigido o orquestrador para só enviar `max_tokens` quando existe um limite específico. Chamadas comuns mantêm compatibilidade com provedores que não recebem esse argumento.
- Atualizados os testes do micro prompt e corrigida a compatibilidade do orquestrador.
- Validação local confirmada pelo usuário em 13/12/2026: os 31 testes automatizados passaram em 0,542 s, sem erros.


## [0.2.10] — Micro-respostas para conversas sociais

- Criado um segundo nível de resposta rápida para saudações, agradecimentos e interações sociais muito curtas.
- O micro-modo usa um prompt de sistema reduzido, orienta respostas de até seis palavras e limita cada geração a 24 tokens.
- Curiosidades e piadas continuam no modo casual compacto normal, sem o limite rígido de seis palavras.
- O provedor agora aceita um limite de tokens específico por requisição, preservando o limite global nas demais respostas.
- Adicionados testes automatizados para classificação, seleção do prompt e envio do limite por requisição; execução local ainda aguarda confirmação.
- Meta solicitada: 0,5–1,0 s em saudações simples. A medição anterior de 3,16 s é a linha de base; o novo tempo ainda não foi medido.


## [0.1.0] — Planejamento inicial

- Criado o repositório Iasmin Local Assistant.
- Documentados propósito, identidade e personalidade inicial.
- Registradas decisões de autonomia proativa e permissões.
- Definido texto e voz como modalidades desejadas.
- Definido Qwen3.5 9B GGUF Q4_K_M como modelo-alvo inicial a validar.
- Registrado hardware de referência: Ryzen 5 3600XT, 16 GB RAM e Radeon RX 580 Vulkan.
- Planejadas memória persistente, ferramentas locais, desenvolvimento de jogos, integração com ComfyUI e companheira de jogo.
- Adicionadas regras iniciais para proteger dados e ações do usuário.


## [0.1.1] — Preparação local

- Clonado o repositório em `%USERPROFILE%\\AI\\Iasmin`.
- Criadas as pastas locais para núcleo, interface, voz, ferramentas, integrações, runtime, modelos, dados, configurações, cache, backups, inicializadores e workspaces.
- Confirmada RX 580 2048SP com 8 GB de VRAM conforme informação do usuário; a consulta WMI inicial foi identificada como limitada pelo campo `AdapterRAM` de 32 bits.
- Preparada a próxima etapa: baixar KoboldCpp nocuda/Vulkan para Windows na pasta local da Iasmin.


## [0.1.2] — Runtime verificado

- Baixado KoboldCpp 1.126.2 `koboldcpp-nocuda.exe` para `runtime/koboldcpp/`.
- SHA-256 local conferido e correspondente ao digest SHA-256 publicado para o asset oficial do GitHub.
- Próximo passo: validar opções CLI e detecção do backend Vulkan antes de carregar o modelo.

- Confirmadas pela saída `--help` as opções `--usevulkan`, `--gpulayers`, `--contextsize` e a versão 1.126.2.

- Confirmado no launcher do KoboldCpp que o backend Vulkan e a Radeon RX 580 aparecem corretamente; o carregamento do modelo continua pendente.

## [0.1.3] — Vulkan detectado e modelo definido

- Confirmado que o launcher do KoboldCpp abriu com Vulkan e listou a Radeon RX 580.
- Fechado o launcher sem carregar modelo.
- Definido como candidato inicial o `unsloth/Qwen3.5-9B-GGUF` — `Qwen3.5-9B-Q4_K_M.gguf`, 5,68 GB.
- Registrado o SHA-256 publicado para validar o arquivo após o download.
- O carregamento e a geração de texto ainda precisam ser testados localmente.

- Pré-download do Qwen: 71,24 GB livres no disco C e 8,26 GB de RAM disponíveis; modelo fixado na revisão `9f870da1e1c96da710c13926d36c6946bb7ebb38` para tornar a verificação SHA-256 reproduzível.

## [0.1.4] — Modelo baixado e verificado

- Baixado `Qwen3.5-9B-Q4_K_M.gguf` da revisão fixada do repositório Unsloth.
- Download concluído com 5.417 MiB transferidos.
- SHA-256 local conferido: `03B74727A860A56338E042C4420BB3F04B2FEC5734175F4CB9FA853DAF52B7E8` (correspondente ao hash esperado).
- Próxima etapa: primeiro carregamento no KoboldCpp usando Vulkan, auto-fit de camadas e contexto conservador.

## [0.1.5] — Primeira geração local

- O usuário abriu a interface KoboldAI Lite no navegador após iniciar o KoboldCpp.
- O Qwen3.5 9B respondeu ao primeiro prompt em português rapidamente, sem erro aparente.
- Próximo passo: observar tokens por segundo e confirmar uso da RX 580 durante a geração, além de testar estabilidade.

- Testada uma resposta longa em português: o Qwen estruturou oito etapas de desenvolvimento de jogos com boa coerência geral e sem erro aparente; ainda mostrou personalidade genérica e algumas escolhas de expressão pouco naturais. Velocidade em tokens/s e estabilidade prolongada ainda não foram medidas.

## [0.1.6] — Diagnóstico do primeiro carregamento

- O KoboldCpp 1.126.2 reconheceu a Radeon RX 580 2048SP pelo Vulkan; memória gráfica detectada: 7.936 MB.
- O Qwen3.5 9B Q4_K_M carregou sem erro aparente. Foram descarregadas 33/33 camadas para GPU (`Vulkan0`).
- Buffers reportados: Vulkan0 4.861,28 MiB; Vulkan_Host 545,63 MiB; cache KV 520 MiB; compute buffer Vulkan0 533,33 MiB.
- AutoFit ativo: resultado `-c 16512 -ngl -1`; contexto reportado pelo llama.cpp `n_ctx=16640`. A interface enviou `max_context_length=16384`.
- Velocidades medidas: 42 tokens gerados em 3,17 s (13,24 tokens/s); 576 tokens em 45,53 s (12,65 tokens/s); prompt de 135 tokens processado a 64,41 tokens/s.
- Inicialização detectou 8.545 MB de RAM disponível; este valor é instantâneo e não representa o consumo máximo durante o uso.
- Flash Attention estava ativado. O log registrou `jinja=false` e heurística `ChatML (Generic)`; revisar template em teste separado, sem alterar uma configuração que já funciona antes de comparar.
- Conclusão: primeira execução funcional e desempenho inicial consistente. Ainda faltam medições de uso de memória em sessão prolongada e testes de estabilidade/qualidade adicionais.

## [0.2.0] — Primeiro núcleo conversacional e memória

- Adicionado adaptador HTTP para a API OpenAI-compatível local do KoboldCpp, usando somente a biblioteca padrão do Python.
- Adicionado prompt-base da personalidade contextual da Iasmin.
- Adicionado orquestrador de conversa com histórico recente.
- Adicionado banco SQLite local para conversas, mensagens e memórias explícitas.
- Adicionados comandos CLI para iniciar conversa, consultar memórias, salvar, corrigir e apagar memórias.
- Adicionada configuração de exemplo e validação para restringir a API a localhost.
- Adicionados testes automatizados iniciais para persistência SQLite e prompt de personalidade.
- Adicionado inicializador PowerShell e documentação de preparação em ambiente Python isolado.
- Os dados em data/ e a configuração privada config/iasmin.local.json permanecem fora do Git.
- A implementação foi enviada ao repositório; execução local e testes automatizados ainda aguardam validação no computador do usuário.

- Criado o ambiente virtual exclusivo `.venv` com Python 3.11.5 no computador do usuário.
- Executados os testes do protótipo: 7 testes passaram (memória SQLite e prompt de personalidade), sem falhas.
- Próximo passo: validar a conversa do CLI com o KoboldCpp em execução e a persistência depois de reiniciar o CLI.

- Testada a aplicação CLI com o KoboldCpp: resposta real em português recebida pela interface própria da Iasmin.
- Memória explícita de projeto salva como registro nº 1 e exibida pelo comando `/memories`.
- A confirmação de persistência após fechar e reabrir o processo permanece pendente.

- Confirmada a persistência SQLite após encerrar e reabrir o CLI: a memória nº 1 foi recuperada com o mesmo conteúdo pelo comando `/memories`.
- Próximo teste: confirmar que o contexto de memória é enviado ao modelo e lembrado numa resposta normal.

- Teste de recuperação contextual aprovado: após reiniciar o CLI, a Iasmin recebeu a memória salva no prompt e respondeu corretamente sobre o projeto, distinguindo a única informação confirmada dos detalhes que ainda não conhece.
- A persistência e a recuperação contextual das memórias explícitas estão validadas. O próximo teste separado é confirmar a recuperação do histórico de mensagens da conversa.

- Teste de histórico entre sessões: o Qwen resumiu corretamente o assunto e a resposta anteriores, mas abriu a resposta dizendo que não tinha acesso ao histórico. O prompt foi reforçado para distinguir histórico recente incluído no contexto de memórias permanentes.
- Adicionados testes automatizados para confirmar que mensagens de sessões anteriores são enviadas ao modelo após reiniciar e que /new mantém conversas separadas. Os novos testes ainda aguardam execução local.

## [0.2.1] — Respostas em fluxo e inspeção do histórico

- Alterada a chamada OpenAI-compatível para usar `stream: true` quando o CLI solicita respostas incrementais.
- Implementado leitor SSE que acumula o texto completo para persistência SQLite e envia cada bloco ao terminal assim que chega.
- Mantido modo não-streaming no adaptador quando chamado sem callback, para compatibilidade.
- Adicionado comando `/history`, que mostra as últimas mensagens da conversa ativa exatamente como persistidas e usadas para montar o contexto enviado ao modelo.
- Adicionados testes automatizados para leitura de blocos SSE, retorno consolidado e fluxo vazio.
- O histórico enviado ao modelo deve ser inspecionado pelo usuário com `/history`; a resposta anterior do Qwen não é prova de que o histórico estava ausente.
- Ainda é necessária validação local da atualização e teste de streaming na instalação KoboldCpp 1.126.2.

- Verificação local do comando `/history` concluída: após iniciar novamente o CLI, o usuário confirmou que mensagens anteriores de usuário e Iasmin continuam listadas no SQLite.
- Isso confirma persistência e leitura do histórico. A interpretação correta pelo Qwen e a exibição incremental do streaming ainda aguardam teste específico.

## [0.2.2] — Separação determinística entre histórico e memória permanente

- Identificado que o orquestrador anexava as memórias permanentes em todas as perguntas e dependia apenas da obediência do modelo para ignorá-las.
- Adicionada detecção de pedidos explícitos para não usar memórias permanentes, normalizando acentos e pontuação em português.
- Quando o pedido é detectado, o orquestrador deixa de consultar/injetar as memórias SQLite naquele turno; o histórico recente da conversa continua sendo enviado.
- Adicionada orientação temporária explícita ao prompt para responder somente com base nas mensagens do histórico.
- Adicionados testes para exclusão real das memórias do contexto, preservação do histórico e manutenção do comportamento normal em perguntas comuns.
- Ainda é necessária execução dos testes e validação local pelo usuário.

- Correção de escopo da memória publicada: pedidos explícitos para não usar memórias permanentes agora removem essas notas do prompt daquele turno, mantendo o histórico recente; os novos testes automatizados aguardam execução local.

## [0.2.3] — Compatibilidade com campos de raciocínio do streaming

- Corrigida a camada SSE: o KoboldCpp pode separar conteúdo de raciocínio em `reasoning_content`, distinto de `delta.content`.
- O cliente continua exibindo somente texto final em `content`; conteúdo de raciocínio nunca é repassado ao terminal.
- Se o fluxo terminar sem texto final, o cliente repete automaticamente a solicitação em modo não-streaming para tentar recuperar a resposta final em vez de apresentar erro vazio.
- Adicionado teste automatizado simulando fluxo com somente `reasoning_content`, validando fallback e garantindo que o conteúdo de raciocínio não seja exibido.
- O fallback foi implementado no repositório, mas ainda precisa ser testado com o Qwen3.5 e KoboldCpp reais no computador do usuário.


## [0.2.4] — Prioridade ao pedido atual e streaming validado

- O usuário confirmou que a resposta agora aparece progressivamente no terminal durante a geração, usando KoboldCpp 1.126.2 e Qwen3.5 9B.
- O item de validação visual do streaming foi marcado como concluído no roadmap. O fallback para fluxos sem conteúdo final ainda não foi validado manualmente no computador.
- Ajustado o prompt-base para deixar explícito que a mensagem mais recente tem prioridade; histórico serve como contexto e não deve ser retomado espontaneamente.
- Incluídas orientações para não substituir perguntas atuais por resumos antigos e para respeitar formatos pedidos, como quantidade de frases.
- Adicionado teste automatizado para a presença dessas regras no prompt. A execução local do conjunto atualizado e a confirmação comportamental com o modelo ainda estão pendentes.


## [0.2.5] — Diretriz de interação por voz

- Registrada a decisão de manter a Iasmin em silêncio durante o processamento do prompt, sem anunciar “Iasmin processando”.
- Na futura interface por voz, a fala deve começar com a resposta propriamente dita, não com avisos repetitivos de processamento.


## [0.2.6] — Reaproveitamento do contexto entre turnos

- A aplicação agora envia o histórico completo da conversa ativa em ordem cronológica, em vez de descartar mensagens antigas após uma janela fixa de 12.
- Isso mantém o prefixo do prompt estável para permitir fast-forward e ContextShift do KoboldCpp, que podem reaproveitar o contexto já processado e evitar reler a conversa inteira a cada turno.
- O comando /history continua mostrando somente as últimas mensagens para facilitar a leitura no terminal; a aplicação envia o histórico completo ao modelo.
- O limite real continua sendo a janela de contexto configurada no KoboldCpp; quando ela enche, o servidor gerencia a remoção dos tokens mais antigos.
- Adicionado teste automatizado garantindo que mensagens além da janela de exibição continuem incluídas no contexto enviado.
- A melhoria está implementada no código, mas o ganho real de tempo precisa ser confirmado no computador do usuário pelos logs de tokens processados por turno.


## [0.2.7] — Reversão da otimização de histórico e proteção de saída

- Revertido o envio do histórico completo. A aplicação voltou a enviar somente as mensagens recentes definidas em `history_messages`, mantendo todo o histórico salvo no SQLite.
- Removida a tentativa especulativa de depender de ContextShift/fast-forward como cache de prompt.
- O adaptador agora filtra blocos `<think>...</think>` de respostas em streaming e não-streaming, inclusive quando as tags chegam divididas entre chunks.
- O campo `reasoning_content` continua sendo ignorado.
- Removido o fallback que repetia a chamada completa ao modelo quando o streaming terminava sem resposta final; agora é apresentado um erro explícito em vez de iniciar outra geração e dobrar o processamento.
- Adicionados testes para janela recente, filtragem de raciocínio dividido em chunks e ausência de segunda geração automática.
- A execução local dos testes e a confirmação de latência restaurada ainda dependem da validação no computador do usuário.


## [0.2.8] — Limpeza de raciocínio antigo no histórico enviado

- Diagnóstico confirmado pelo log: Jinja está ativo com `enable_thinking=false`, e as novas respostas já não exibem `<think>`.
- O prefill ainda recebeu 2.619–2.715 tokens e levou 31,57–33,23 segundos; a geração final levou aproximadamente 2,28–3,36 segundos.
- Mensagens antigas do assistente, gravadas antes do filtro, ainda continham grandes blocos `<think>` e eram reenviadas nas últimas 12 mensagens.
- O orquestrador agora remove blocos de raciocínio das mensagens históricas antes de enviá-las. Mensagens contendo somente raciocínio sem resposta final são omitidas do contexto, mas permanecem intactas no SQLite.
- O comando `/history` também oculta blocos antigos de raciocínio.
- Adicionados testes para respostas antigas, blocos sem fechamento e proteção contra vazamento.
- A redução real do tempo de prefill ainda precisa ser confirmada no computador do usuário.


- Validação local confirmada pelo usuário em 13/12/2026: os 21 testes automatizados da versão 0.2.8 passaram. A medição real do tempo de prefill após a limpeza do histórico permanece pendente.


- Teste real de desempenho após limpeza do histórico (13/12/2026): o primeiro prompt processou 1.167 tokens em 12,40 s (94,08 tokens/s); o segundo, 1.119 tokens em 11,58 s (96,67 tokens/s).
- Comparação com a medição anterior (2.619 tokens em 31,57 s): redução de aproximadamente 55–57% na quantidade de tokens do prompt e de 61–63% no tempo de processamento.
- Duas respostas reais foram concluídas; nenhuma exibiu `<think>`. O usuário confirmou melhora perceptível de velocidade.
- Ainda falta comparar a qualidade em programação com níveis de esforço de raciocínio diferentes, sem alterar a configuração global no momento.


## [0.2.9] — Modo rápido para conversas casuais

- Criado um caminho específico para cumprimentos e bate-papo curto reconhecidos por uma lista conservadora de frases completas.
- Nesse caminho, a Iasmin envia somente um prompt compacto e a mensagem atual; memórias e histórico não são enviados naquele turno. Todas as mensagens continuam sendo salvas normalmente no SQLite.
- Mensagens que mencionam continuidade, projetos ou perguntas sobre o histórico não entram nesse caminho rápido.
- Adicionado controle por requisição de `chat_template_kwargs.enable_thinking`: falso por padrão e verdadeiro para pedidos reconhecidos como programação, depuração, implementação ou trabalho técnico.
- Essa substituição por requisição é suportada pela API do KoboldCpp com Jinja, permitindo manter o thinking desligado no launcher e ativá-lo pontualmente para trabalho técnico.
- Adicionados testes para detecção conservadora, prompt compacto, preservação do histórico em pedidos técnicos e parâmetro de thinking.
- A execução desses novos testes e o ganho de latência no computador do usuário ainda aguardam validação.


- Validação real do modo casual no computador do usuário (13/12/2026): cumprimento processou 110 tokens em 1,79 s (61,32 tokens/s), gerou 18 tokens em 1,34 s e terminou em 3,16 s. O payload confirmou `enable_thinking=false`.
- Validação real do modo técnico: pedido para programar uma função de ordenação em Python processou 1.276 tokens em 13,87 s e gerou 511 tokens em 40,05 s (12,76 tokens/s), totalizando 53,95 s. O payload confirmou `enable_thinking=true`.
- O raciocínio interno do modo técnico não apareceu no terminal do CLI; a resposta final com código e explicação foi exibida normalmente.
- O modo casual obteve resposta muito mais rápida. O custo temporal do thinking técnico deverá ser avaliado em tarefas de maior complexidade antes de calibrar os critérios de ativação.
