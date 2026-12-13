# Iasmin Local Assistant

**Iasmin** é uma assistente virtual local para Windows, planejada para conversar naturalmente, lembrar o contexto autorizado pelo usuário e futuramente executar tarefas permitidas no computador.

A meta é construir uma companheira digital útil — por texto e voz — que também ajude a programar, organizar projetos, trabalhar com o ComfyUI e participar de jogos por integrações explícitas.

> **Estado atual:** KoboldCpp 1.126.2 com Qwen3.5 9B já foi validado no computador do usuário. O protótipo de terminal já conversa com o modelo e mantém memórias SQLite entre reinícios. O streaming e a exclusão determinística de memórias por pedido explícito foram implementados e aguardam novo teste local.

## Objetivos

- Conversa natural em português por texto e voz.
- Personalidade equilibrada: casual, bem-humorada, inteligente, estratégica, carinhosa quando o contexto pedir e capaz de discordar respeitosamente.
- Memória persistente, consultável e editável pelo usuário.
- Execução local, priorizando ferramentas gratuitas e sem mensalidade.
- Ajuda prática em programação: ler projetos, propor alterações, editar arquivos, executar testes e explicar resultados.
- Integração opcional com ComfyUI.
- Participação em jogos: primeiro por integração com jogos próprios; suporte experimental para jogos externos quando tecnicamente apropriado.
- Autonomia proativa dentro de permissões claras e revogáveis.

## Perfil inicial

| Campo | Decisão |
|---|---|
| Nome | Iasmin |
| Personalidade | Natural, espontânea, bem-humorada e com opiniões próprias |
| Relação conversacional | Namoradinha virtual adulta (18+), com carinho natural e sem transformar todo assunto em romance |
| Autonomia | Proativa, dentro de permissões configuradas |
| Comunicação | Texto e voz |
| Idioma principal | Português brasileiro coloquial |
| Execução | Local no Windows |
| Custo desejado | Sem mensalidade; priorizar software e modelos locais |
| Avatar de referência | Mulher adulta jovem em estilo anime, cabelo lilás, olhos azul-violeta e acessório de gatinho |
| Romance/companhia | Dinâmica afetiva escolhida pelo usuário; respeita limites e pode ser pausada ou desativada |

Iasmin é uma personagem/assistente de IA simulada. O projeto não pressupõe consciência, sentimentos reais ou experiência subjetiva.

## Hardware e primeiro resultado

- Windows 11.
- AMD Ryzen 5 3600XT.
- 16 GB de RAM.
- AMD Radeon RX 580 2048SP com 8 GB de VRAM informados pelo usuário.
- KoboldCpp 1.126.2 com backend Vulkan.
- Modelo: Qwen3.5 9B GGUF Q4_K_M da Unsloth.

Diagnóstico do primeiro carregamento:
- RX 580 detectada pelo Vulkan com 7.936 MB de memória gráfica reportada.
- 33/33 camadas descarregadas para GPU.
- Geração medida entre 12,65 e 13,24 tokens/s nos dois testes iniciais.
- Ainda faltam testes de estabilidade prolongada e medição de uso de memória durante conversas longas.

## Primeiro protótipo local

O núcleo conversacional está em Python e usa somente a biblioteca padrão nesta etapa — nenhuma dependência externa é necessária.

- API do KoboldCpp em localhost.
- Prompt de sistema para a personalidade da Iasmin.
- Histórico recente salvo em SQLite.
- Memórias duradouras somente quando o usuário pede para guardar.
- Comandos para listar, corrigir e apagar memórias.

Consulte [docs/LOCAL_MVP.md](docs/LOCAL_MVP.md) para configurar o ambiente e iniciar o protótipo. O banco e os demais dados pessoais permanecem no computador e são ignorados pelo Git.

## Segurança e autonomia

1. Acesso futuro limitado a pastas de trabalho autorizadas pelo usuário.
2. Alterações de código devem apresentar resumo/diff e manter possibilidade de desfazer.
3. Exclusões, instalações, alterações de sistema, comandos privilegiados e ações externas exigem confirmação explícita.
4. O primeiro protótipo não executa comandos nem tem acesso aos arquivos do usuário.
5. Segredos, tokens, senhas e dados pessoais não devem ser gravados no repositório.
6. A autonomia pode ser pausada, limitada ou revogada a qualquer momento.

## Documentação

- [ROADMAP](ROADMAP.md) — etapas e critérios de conclusão.
- [Arquitetura](docs/ARCHITECTURE.md) — componentes e comunicação.
- [Personalidade](docs/PERSONALITY.md) — identidade conversacional da Iasmin.
- [Registro de decisões](docs/DECISIONS.md) — decisões técnicas e de produto.
- [Protótipo local](docs/LOCAL_MVP.md) — instalação, comandos e memória.

## Privacidade do repositório

Modelos GGUF, banco SQLite, conversas, arquivos locais, configurações privadas e segredos não devem ser enviados ao GitHub. O repositório contém somente código e documentação. O ComfyUI Vulkan existente permanece independente e não tem seu Python ou modelos copiados para a Iasmin.
