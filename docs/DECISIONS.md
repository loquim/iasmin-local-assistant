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

**Observação:** confirmar a quantidade exata de VRAM e driver instalado durante a fase de validação.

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

**Decisão:** manter o máximo possível dos componentes da Iasmin dentro de uma única pasta-raiz no Windows, sugerida como `%USERPROFILE%\AI\Iasmin\`.

**Inclui:** código, ambiente Python, runtime do modelo, modelos LLM/STT/TTS, configurações, memória, conversas, logs, cache, backups e inicializadores.

**Exceções:** drivers AMD/Vulkan e dependências do Windows permanecem no sistema. O ComfyUI Vulkan existente não será movido nem duplicado; a integração será feita pela API local.

**Motivo:** reduzir a desorganização, facilitar backups, reinstalação, migração para outro disco e manutenção.


## D-016 — Diagnóstico de hardware confirmado

**Data:** 12/12/2026.

**Resultado:** Windows identificou AMD Radeon RX 580 2048SP e driver 31.0.21925.1001. O usuário informou que a placa possui 8 GB de VRAM. A consulta Win32_VideoController.AdapterRAM reportou 4 GB, mas essa propriedade é uint32 e não consegue representar valores acima de 4.294.967.295 bytes; portanto, não confirma uma placa de 4 GB. O sistema reportou 15,95 GB de RAM total, 7,69 GB livres no momento da medição e 71,33 GB livres no disco C. A pasta existente do ComfyUI Vulkan foi encontrada em `%USERPROFILE%\AI\ComfyUI-Vulkan`.

**Implicações:** usar o modelo 9B em quantização GGUF Q4_K_M com offload parcial entre Vulkan e CPU. Começar com contexto reduzido e fechar o ComfyUI durante os primeiros testes de carga para reduzir pressão de memória. Confirmar o espaço livre novamente antes do download.


## D-017 — Runtime e arquivo do primeiro modelo

**Decisão:** primeira tentativa com KoboldCpp 1.126.2 para Windows, build `koboldcpp-nocuda.exe`, backend Vulkan, e Qwen3.5 9B GGUF Q4_K_M (`vultr/Qwen3.5-9B-GGUF`, arquivo de aproximadamente 6,13 GB).

**Motivo:** documentação atual do KoboldCpp recomenda a build nocuda com Vulkan para placas AMD no Windows; o mantenedor confirmou suporte ao Qwen 3.5 em versões recentes. O modelo GGUF tem licença Apache-2.0 indicada no repositório de distribuição.

**Limites:** ainda precisa ser validado no computador. A RX 580 possui 8 GB VRAM conforme informado pelo usuário; ainda assim, Q4_K_M requer espaço adicional para contexto e buffers, portanto o uso de offload parcial será medido. Começar com contexto pequeno e sem ComfyUI aberto. Não baixar o encoder visual na primeira etapa.


## D-018 — Divergência na medição de VRAM

**Decisão:** considerar 8 GB de VRAM na RX 580 2048SP conforme informação do usuário, até a confirmação por ferramenta adequada.

**Motivo:** o diagnóstico anterior consultou `Win32_VideoController.AdapterRAM`, que é declarado pela Microsoft como `uint32` em bytes. Esse tipo não consegue representar mais de 4.294.967.295 bytes, de modo que a leitura de 4 GB não comprova que a placa tenha apenas 4 GB.

**Ação:** confirmar a capacidade com GPU-Z ou AMD Software: Adrenalin antes de ajustar o offload do modelo. Não usar AdapterRAM como fonte definitiva para placas acima de 4 GB.
