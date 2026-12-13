# Arquitetura inicial

## Princípio

A aplicação da Iasmin deve ser independente do fornecedor/runtime do modelo. O cérebro gera respostas e propõe chamadas de ferramentas; a aplicação valida permissões, executa ferramentas e devolve resultados. O modelo nunca recebe acesso irrestrito ao sistema operacional.

## Componentes

```text
Desktop UI (texto, voz, avatar, permissões)
             |
      Conversation Orchestrator
       /        |          \
    Memory   Model API   Tool Registry
                |             |
        KoboldCpp/Vulkan   Permission Gate
                              |
                  +-----------+-----------+
                  |           |           |
               Files/Git   Dev/Test   Integrations
                                       |       |
                                    ComfyUI  Game Bridge

Speech-to-Text ---> Orchestrator ---> Text-to-Speech
```

## 1. Interface desktop

Responsabilidades:
- Chat de texto e controles de voz.
- Estado da conexão com o modelo.
- Indicador visível de microfone ativo, ferramenta em execução e pedido de aprovação.
- Visualização de diffs antes de gravar alterações.
- Configurações de personalidade, memória e permissões.

A tecnologia da interface ainda será escolhida após um protótipo. PySide6 é um candidato; evitar assumir a escolha antes de validar empacotamento e desempenho.

## 2. Orquestrador de conversa

- Mantém o fluxo entre UI, memória, modelo e ferramentas.
- Monta contexto com limites de tokens.
- Diferencia fatos confirmados, hipóteses e conteúdo recuperado.
- Registra resultados reais de ferramentas; não permite que o modelo declare sucesso sem retorno da ferramenta.
- Trata falhas e permite cancelamento.

## 3. Adaptador de modelo

Primeiro runtime candidato: KoboldCpp servindo um modelo GGUF por API local.

Modelo-alvo inicial: Qwen3.5 9B Q4_K_M. É uma meta a validar, não uma garantia de desempenho na RX 580. O adaptador deve permitir substituir o runtime/modelo sem reescrever a UI ou as ferramentas.

Configuração inicial de teste:
- Backend Vulkan.
- Contexto inicial modesto, por exemplo 4k tokens.
- Ajustar GPU layers e threads por benchmark.
- Não assumir offload total para GPU.
- Monitorar memória e estabilidade; evitar rodar simultaneamente com cargas pesadas do ComfyUI durante os primeiros testes.

A URL da API, portas e caminhos de modelos ficam em configuração local ignorada pelo Git.

## 4. Memória

SQLite local, dividido conceitualmente em:
- Conversas e resumos.
- Perfil e preferências definidos pelo usuário.
- Projetos, tarefas, roadmaps e decisões.
- Memórias candidatas, aguardando confirmação quando necessário.

Requisitos:
- Mostrar origem/data de memórias importantes.
- Corrigir, exportar e apagar memória.
- Não guardar senhas, tokens, números de documentos ou dados sensíveis sem necessidade.
- Não inferir fatos pessoais a partir de uma conversa isolada.
- Fornecer mecanismo de esquecimento controlado pelo usuário.

Busca semântica/vectorial é opcional e posterior; iniciar com SQL e busca textual simples.

## 5. Registro e execução de ferramentas

Cada ferramenta deve ter:
- Nome e descrição explícitos.
- Schema de entrada validado.
- Diretórios/recursos permitidos.
- Nível de risco.
- Resultado estruturado e registro da execução.

Níveis iniciais:
- Leitura em workspace permitido: pode ser automática após configuração.
- Escrita/edição: criar diff e backup; aprovação configurável.
- Terminal, instalação, exclusão, privilégios e ações externas: confirmação obrigatória.
- Nenhuma ferramenta deve executar shell arbitrário produzido livremente pelo modelo.

## 6. Ferramentas de desenvolvimento

- Workspace configurado pelo usuário.
- Leitura de estrutura, arquivos e documentação.
- Git: status, diff, branch e commit.
- Edição com backup e diff.
- Executores de teste/build com comandos permitidos por projeto.
- Relatório de erros e resultados.

Começar com projetos de demonstração e cópias de trabalho. Não editar automaticamente pastas fora do workspace autorizado.

## 7. Voz

Pipeline candidato:

```text
Microfone -> STT local -> Orquestrador -> Modelo
                                      -> Resposta -> TTS local -> Áudio
```

- STT candidato: whisper.cpp.
- TTS candidato: Piper.
- Microfone desligado por padrão.
- Push-to-talk primeiro; palavra de ativação somente se desejada e após teste.
- Áudio local, indicador visível e botão para interromper reprodução.

## 8. Integração com ComfyUI

Adaptador opcional via API local e workflow JSON.
- Não modificar a instalação do ComfyUI Vulkan.
- Validar workflow antes de enviar.
- Consultar fila e resultado.
- Exigir confirmação para operações que alterem configuração ou arquivos.
- Modelos e imagens não são versionados neste repositório.

## 9. Ponte para jogos

### Jogos próprios/instrumentados
O jogo envia estado estruturado e conjunto de ações válidas. A Iasmin seleciona uma ação de uma lista permitida. O jogo valida cooldown, alcance, recursos, estado e regras antes de executar.

A IA não escreve diretamente na memória do jogo nem altera o estado autoritativo.

Protocolo candidato: WebSocket local com mensagens JSON versionadas.

### Jogos de terceiros
Captura de tela e automação de entrada são experimentais. Podem ser imprecisas, sofrer latência ou ser proibidas por regras/anticheat. Não contornar controles de segurança.

## 10. Persistência e privacidade

- Código e documentação neste repositório.
- Modelos GGUF, vozes, banco local, logs e dados pessoais fora do Git.
- Nunca incluir segredos, tokens ou caminhos pessoais no histórico Git.
- O usuário deve conseguir desativar rede, microfone, ferramentas e autonomia separadamente.


## 11. Estrutura de instalação centralizada

A Iasmin deve manter aplicação, runtime, modelos, memória e configurações em uma única pasta-raiz no Windows. Caminho sugerido:

```text
%USERPROFILE%\AI\Iasmin\  # clone Git + instalação local
├── core/                   # Núcleo, orquestração e memória
├── interface/              # Interface desktop e avatar
├── voice/                  # Reconhecimento e síntese de voz
├── tools/                  # Ferramentas locais com permissões
├── integrations/           # ComfyUI, editores e jogos
├── .venv/                  # Ambiente Python exclusivo da Iasmin
├── runtime/
│   └── koboldcpp/          # Executável/runtime local
├── models/
│   ├── llm/                # Modelos GGUF
│   ├── stt/                # Modelos de reconhecimento de fala
│   └── tts/                # Vozes e modelos de síntese
├── data/
│   ├── memory/             # Memória persistente
│   ├── conversations/      # Histórico local
│   └── logs/               # Registros
├── config/                 # Configuração local
├── cache/                  # Cache descartável
├── backups/                # Cópias de segurança
├── launchers/              # Inicializadores .bat/.ps1
└── workspaces/             # Projetos que o usuário autorizar
```

O checkout Git pode ocupar essa própria pasta-raiz. Dados pessoais, modelos, ambientes virtuais, cache e logs devem ser ignorados pelo Git e nunca enviados ao repositório.

### Limites da centralização

- O ComfyUI Vulkan que já funciona permanece em seu diretório atual. A Iasmin usa a API local configurada pelo usuário, sem duplicar modelos nem modificar seu ambiente Python.
- Drivers AMD/Vulkan e dependências compartilhadas do Windows podem continuar instalados no sistema.
- Não instalar ferramentas ou runtimes em diretórios globais sem necessidade.
- Todos os caminhos devem ser relativos à raiz ou definidos em configuração local, nunca codificados com o nome de usuário.
- A aplicação deve detectar quando um runtime ou modelo está ausente e explicar como restaurá-lo.
- O clone Git do projeto fica diretamente na pasta-raiz; os binários e modelos locais são ignorados pelo Git.
- Deve ser possível mover a pasta-raiz para outro disco atualizando somente a configuração, desde que caminhos externos como o ComfyUI sejam novamente apontados.


## 12. Compatibilidade inicial confirmada por documentação

- Runtime escolhido para o primeiro teste: KoboldCpp **1.126.2**, arquivo Windows `koboldcpp-nocuda.exe`, com backend Vulkan. O projeto recomenda a build nocuda + Vulkan para GPUs AMD no Windows.
- O responsável do KoboldCpp confirmou que Qwen 3.5 é suportado em versões recentes; uma issue antiga de falha foi encerrada após orientar a atualização para uma versão atual. Isso não substitui o teste local com o arquivo escolhido.
- Modelo-alvo: `vultr/Qwen3.5-9B-GGUF`, arquivo `Qwen3.5-9B-Q4_K_M.gguf`, cerca de 6,17 GB, licença indicada Apache-2.0.
- O encoder visual `mmproj` não será baixado na primeira etapa; começaremos somente com conversa por texto.
- O usuário informa que a RX 580 2048SP tem 8 GB de VRAM. A leitura WMI anterior indicou 4 GB via AdapterRAM (uint32), que não representa capacidades acima de aproximadamente 4 GB; confirmar com GPU-Z ou AMD Software. Mesmo com 8 GB, iniciar com offload parcial e contexto pequeno, medindo buffers e memória de trabalho. A quantidade de camadas será medida, não presumida.
