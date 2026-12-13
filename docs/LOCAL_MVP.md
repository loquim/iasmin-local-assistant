# Protótipo local de conversa e memória

## O que esta primeira entrega faz

- Conversa com o KoboldCpp pela API OpenAI-compatível em localhost, exibindo a resposta em fluxo conforme os blocos chegam.
- Comando `/history` para inspecionar as mensagens recentes que também são enviadas ao modelo.
- Usa um prompt de sistema estável para a identidade e o tom da Iasmin.
- Mantém as últimas mensagens da conversa para dar continuidade ao diálogo.
- Armazena conversas e memórias confirmadas pelo usuário em SQLite.
- Permite listar, corrigir e apagar memórias.
- Não executa comandos do sistema nem chama ferramentas externas.

Esta entrega é uma interface de terminal. Ainda não é a interface desktop definitiva, não tem voz e não possui acesso aos arquivos do computador.

## Requisitos

- Windows 10/11.
- Python 3.11.
- KoboldCpp iniciado e o modelo carregado.
- Nenhuma biblioteca Python de terceiros é necessária nesta etapa.

O ambiente Python deve ser próprio da Iasmin. Não use nem altere o ambiente virtual do ComfyUI.

## Preparação

Na pasta raiz do projeto, atualize os arquivos:

    git pull --ff-only origin main

Crie o ambiente isolado:

    py -3.11 -m venv .venv

Execute os testes:

    .\.venv\Scripts\python.exe -m unittest discover -s tests -v

Inicie o KoboldCpp normalmente e aguarde a mensagem de API ativa na porta 5001. Depois abra outro PowerShell na raiz do projeto e execute:

    .\launchers\iasmin-chat.ps1

## Memória

O banco será criado localmente em:

    data/memory/iasmin.sqlite3

A pasta data/ e arquivos SQLite são ignorados pelo Git. Não envie o banco ao repositório nem compartilhe o arquivo sem revisar seu conteúdo.

A memória de longo prazo é explícita: Iasmin não salva automaticamente tudo o que você diz. Use:

- /remember texto
- /remember projeto: descrição
- /remember preferencia: descrição
- /memories
- /history
- /edit ID | texto corrigido
- /forget ID

Categorias aceitas: geral, preferencia, perfil, projeto e decisao.

O histórico de conversa é salvo automaticamente no banco local para permitir continuidade. /new inicia uma conversa separada; as memórias confirmadas continuam disponíveis em todas as conversas.

## Configuração opcional

Copie config/iasmin.example.json para config/iasmin.local.json e edite a cópia local. Esse arquivo é ignorado pelo Git. A API é restringida a localhost nesta primeira versão, para evitar enviar conversas por uma URL remota sem intenção.

Ajustes disponíveis: URL local, nome de modelo informado ao endpoint, tempo limite, temperatura, limite de tokens, quantidade de mensagens recentes e limite de caracteres de memória.

## Limitações conhecidas

- Não há resumo automático de conversas longas.
- O streaming mostra texto incrementalmente; o tempo até o primeiro bloco ainda depende do processamento do prompt pelo modelo.
- A memória não faz busca semântica; as notas são inseridas como contexto textual limitado.
- Não há sincronização em nuvem.
- A interface KoboldAI Lite e o CLI são duas interfaces separadas, mas podem usar o mesmo KoboldCpp.
- O CLI não oferece ferramentas para ler/escrever arquivos do usuário. Essa função será implementada depois, com diretórios autorizados, diff e confirmação.
