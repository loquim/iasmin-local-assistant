# Iasmin Local Assistant

**Iasmin** é um projeto de assistente virtual local para Windows, pensado para conversar naturalmente com o usuário, lembrar o contexto dos projetos e executar tarefas autorizadas no computador.

A meta é construir uma companheira digital útil — por texto e voz — que também ajude a programar, organizar projetos, trabalhar com o ComfyUI e participar de jogos por integrações explícitas.

> **Estado atual:** planejamento e documentação inicial. Nenhuma funcionalidade descrita como futura deve ser considerada implementada até existir código e testes no repositório.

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
| Personalidade | Equilibrada, natural e espontânea |
| Autonomia | Proativa, dentro de permissões configuradas |
| Comunicação | Texto e voz |
| Idioma principal | Português brasileiro |
| Execução | Local no Windows |
| Custo desejado | Sem mensalidade; priorizar software e modelos locais |
| Avatar de referência | Mulher adulta em estilo anime, cabelo lilás, olhos azul-violeta e acessório de gatinho |
| Romance/companhia | Recurso opcional de interação afetiva e roleplay ficcional, com preferências e limites configuráveis |

Iasmin é uma personagem/assistente de IA simulada. O projeto não pressupõe consciência, sentimentos reais ou experiência subjetiva.

## Hardware de desenvolvimento conhecido

- Windows 11.
- AMD Ryzen 5 3600XT.
- 16 GB de RAM.
- AMD Radeon RX 580 2048SP com 8 GB de VRAM, usando Vulkan (capacidade informada pelo usuário; confirmar com GPU-Z/AMD Software).
- Driver informado pelo Windows: 31.0.21925.1001 (confirmar estabilidade com KoboldCpp).

O hardware é limitado para modelos grandes. No diagnóstico de 12/12/2026, o Windows informou 15,95 GB de RAM total, cerca de 7,69 GB livres naquele momento e 71,33 GB livres no disco C. Esses valores de memória livre e disco são momentâneos e devem ser conferidos novamente antes de baixar/carregar o modelo. O projeto deve permitir descarregar parte do trabalho para a CPU, reduzir o contexto e ajustar camadas na GPU. O modelo 9B não caberá inteiramente na VRAM de 8 GB depois de considerar buffers, contexto e memória de trabalho; planejar offload parcial e medir o uso real.

## Direção técnica inicial

A arquitetura deve separar a aplicação da inferência do modelo. A primeira configuração a testar é:

- **Modelo-alvo:** Qwen3.5 9B em GGUF, quantização Q4_K_M, sujeito a testes reais de compatibilidade, memória e desempenho.
- **Runtime candidato:** KoboldCpp com backend Vulkan e API local compatível.
- **Aplicação e ferramentas:** Python, com interface desktop escolhida após um protótipo funcional.
- **Memória:** SQLite e arquivos legíveis pelo usuário; busca semântica poderá ser adicionada depois.
- **Voz:** reconhecimento local de fala e síntese local de voz como módulos opcionais.
- **Integrações:** APIs locais e adaptadores isolados para ComfyUI, editor de código e jogos.

As tecnologias são escolhas iniciais, não compromissos irreversíveis. Devem ser validadas no computador real antes de ampliar o projeto.

## Princípios de segurança e autonomia

1. Acesso limitado a pastas de trabalho autorizadas pelo usuário.
2. Leitura pode ser automática dentro dos diretórios permitidos.
3. Alterações de código devem apresentar resumo/diff e manter possibilidade de desfazer.
4. Exclusões, instalações, alterações de sistema, comandos privilegiados e ações externas exigem confirmação explícita.
5. Comandos de terminal devem usar uma lista de operações permitidas; não executar texto arbitrário recebido do modelo.
6. Segredos, tokens, senhas e dados pessoais não devem ser gravados no repositório nem enviados ao modelo sem necessidade.
7. A autonomia pode ser pausada, limitada ou revogada pelo usuário a qualquer momento.
8. A Iasmin deve explicar quando não souber algo e não afirmar que executou uma ação sem confirmação do programa.

## Documentação

- [ROADMAP](ROADMAP.md) — etapas e critérios de conclusão.
- [Arquitetura](docs/ARCHITECTURE.md) — componentes e comunicação.
- [Personalidade](docs/PERSONALITY.md) — identidade conversacional da Iasmin.
- [Registro de decisões](docs/DECISIONS.md) — decisões técnicas e de produto.

## Desenvolvimento

O projeto ainda está em fase de planejamento. Cada etapa deverá produzir uma entrega pequena, testável e documentada. Não instalar todos os componentes de uma vez nem comprometer a instalação funcional do ComfyUI Vulkan.

## Licença

A licença ainda não foi escolhida. Não presumir permissões de redistribuição para modelos, vozes, imagens ou dependências de terceiros.


## Instalação centralizada no Windows

A instalação da Iasmin deve ficar concentrada em uma única pasta-raiz, para evitar espalhar runtimes, modelos, voz, memória e configurações pelo computador.

Caminho sugerido:

```text
%USERPROFILE%\AI\Iasmin\
```

A estrutura prevista está documentada em [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). O repositório Git pode ficar nessa própria pasta; arquivos grandes e dados locais serão ignorados pelo Git.

**Exceção planejada:** o ComfyUI Vulkan já instalado continuará na localização atual. A Iasmin fará integração por API local, sem duplicar modelos nem mover a instalação existente. Drivers AMD/Vulkan e componentes do próprio Windows continuam sendo dependências do sistema; portanto, a proposta é uma instalação concentrada/portável, não uma promessa de que absolutamente nenhum componente ficará fora da pasta.
