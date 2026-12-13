# Arquitetura inicial

## Princípio

A aplicação da Iasmin deve ser independente do fornecedor/runtime do modelo. O cérebro gera respostas e propõe chamadas de ferramentas; a aplicação valida permissões, executa ferramentas e devolve resultados. O modelo nunca recebe acesso irrestrito ao sistema operacional.

## Componentes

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

## 1. Interface

O primeiro protótipo é uma interface de terminal em core/cli.py. A interface desktop será escolhida após validar o núcleo. A interface futura deve exibir estado da conexão, histórico, controles de voz, permissões e diffs antes de gravar alterações.

## 2. Orquestrador

core/assistant.py mantém o fluxo entre memória e adaptador de modelo. Monta o prompt de sistema, seleciona as últimas mensagens conforme a configuração `history_messages`, envia o pedido e registra a resposta somente quando a API retorna conteúdo válido.

O envio de histórico completo foi testado e revertido após o usuário observar latência muito maior e piora na saída. O histórico permanece integralmente salvo no SQLite, mas somente a janela recente configurada é enviada ao modelo em cada turno. Antes do envio, respostas antigas do assistente passam pelo filtro de `<think>`; mensagens que contenham apenas raciocínio interno incompleto são omitidas do contexto, sem apagar os registros originais do banco.

Saudações, agradecimentos e interações sociais muito curtas reconhecidas por uma lista conservadora usam um micro prompt e somente a mensagem atual, sem histórico ou memórias naquele turno. O prompt orienta uma resposta natural, espontânea e proporcional, sem exigir uma contagem fixa de palavras; a requisição limita a saída a 24 tokens como teto, não como tamanho obrigatório. Outros pedidos casuais curtos (por exemplo, uma curiosidade ou piada) mantêm o prompt compacto normal. Todas as mensagens continuam sendo persistidas normalmente. Mensagens curtas com referências contextuais (por exemplo, “por que ele fez isso?”) não devem entrar no modo compacto: a classificação precisa preservar o histórico recente quando a frase depender do que ocorreu antes. Os prompts compacto e micro também carregam o núcleo da personalidade, para que o modo rápido não transforme Iasmin em uma assistente genérica. Para chamadas que não precisam de limite específico, o orquestrador não envia o argumento opcional `max_tokens`, preservando compatibilidade com provedores que implementem a interface anterior. Pedidos de trabalho técnico reconhecidos por termos explícitos podem ativar thinking via `chat_template_kwargs.enable_thinking` na requisição OpenAI compatível; o padrão é falso. Ainda não há resumo automático de sessões longas.

A personalidade é definida em `core/personality.py`: identidade e estilo são estáveis, enquanto o esforço de raciocínio é decidido por requisição. Preferências e variações de humor são apresentadas como simulação conversacional; não representam estados internos reais. Recusas precisam corresponder a um limite real, e preferências leves podem aparecer em brincadeiras ou roleplay permitido sem bloquear solicitações inofensivas.

## 3. Adaptador de modelo

Runtime testado: KoboldCpp 1.126.2, build Windows nocuda, backend Vulkan, API OpenAI-compatível em localhost:5001/v1.

Modelo testado: Qwen3.5 9B GGUF Q4_K_M da Unsloth.

Primeiro diagnóstico local:
- Radeon RX 580 2048SP identificada como dispositivo Vulkan.
- 33/33 camadas descarregadas para GPU.
- 12,65 tokens/s em uma resposta de 576 tokens; 13,24 tokens/s em uma resposta de 42 tokens.
- Processamento do prompt de 135 tokens: 64,41 tokens/s.
- AutoFit definiu contexto de aproximadamente 16K tokens. O uso prolongado de RAM/VRAM ainda precisa ser medido.

A aplicação deve manter o runtime configurável e aceitar outro endpoint compatível sem reescrever a memória ou a interface.

## 4. Memória

Primeira implementação em core/memory.py usa SQLite em data/memory/iasmin.sqlite3.

- Conversas e mensagens recentes são persistidas automaticamente no computador.
- Memórias de longo prazo são explícitas: o usuário usa /remember.
- O CLI oferece /memories, /edit e /forget.
- Quando o usuário pede explicitamente para não usar memórias permanentes, o orquestrador omite as notas SQLite do prompt daquele turno e mantém o histórico da conversa.
- O comando /history permite inspecionar as mensagens recentes que são enviadas ao modelo.
- A API do KoboldCpp é chamada em modo SSE quando o CLI fornece callback, para exibir os blocos de texto enquanto são gerados.
- O adaptador remove blocos `<think>...</think>` e ignora `reasoning_content`; mensagens históricas antigas do assistente também são limpas antes de montar o prompt.
- O adaptador remove blocos de raciocínio delimitados por `<think>` e ignora `reasoning_content`; se o fluxo não trouxer resposta final, não dispara automaticamente uma segunda geração completa.
- Os dados em data/ são ignorados pelo Git.
- A próxima etapa poderá acrescentar edição pela interface e exportação JSON.
- Busca semântica/vectorial é opcional e posterior; iniciar com SQL e busca textual simples.

## 5. Adaptador KoboldCpp

core/provider.py usa somente urllib da biblioteca padrão para enviar mensagens à rota /v1/chat/completions de localhost.

A configuração opcional fica em config/iasmin.local.json, ignorada pelo Git. A URL é validada para aceitar somente localhost nesta versão inicial. O campo `chat_template_kwargs.enable_thinking` é enviado por requisição para alternar thinking, conforme o modo identificado pelo orquestrador.

## 6. Ferramentas e permissões

O primeiro CLI não executa comandos e não tem acesso aos arquivos do usuário. As ferramentas locais serão adicionadas depois com schemas validados, pastas autorizadas, diffs, backups e confirmações para operações arriscadas. Nunca executar shell arbitrário produzido pelo modelo.

## 7. Voz

Pipeline futuro: microfone -> STT local -> orquestrador -> modelo -> TTS local -> áudio.

Candidatos: whisper.cpp e Piper. Microfone desligado por padrão; push-to-talk primeiro.

## 8. Integração com ComfyUI

Adaptador futuro via API local. Não modificar a instalação ComfyUI Vulkan existente, não duplicar seus modelos e não reutilizar seu ambiente Python.

## 9. Ponte para jogos

Para jogos próprios/instrumentados, o jogo fornece estado estruturado e ações válidas; o jogo valida cooldown, alcance, recursos e regras antes de executar. Automação de jogos de terceiros permanece experimental e deve respeitar regras e anticheat.

## 10. Persistência e privacidade

Código e documentação ficam no repositório. Modelos, banco local, logs e dados pessoais permanecem fora do Git. O usuário precisa conseguir listar, editar e apagar memórias.
