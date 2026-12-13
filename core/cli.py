"""Interface de terminal da Iasmin; primeira versão sem dependências externas."""

from .assistant import IasminAssistant
from .config import ConfigError, load_config
from .memory import MEMORY_CATEGORIES
from .provider import ProviderError, strip_reasoning_tags


HELP_TEXT = """
Comandos:
  /help                 mostra esta ajuda
  /new                  começa uma conversa nova
  /history              mostra as últimas mensagens enviadas como contexto
  /memories             lista as memórias salvas
  /remember texto       salva uma memória confirmada por você
  /remember projeto: ... salva uma memória com categoria
  /edit ID | texto      corrige uma memória
  /forget ID            apaga uma memória
  /exit                 encerra a Iasmin

Categorias: geral, preferencia, perfil, projeto, decisao
A Iasmin não salva automaticamente fatos duradouros. Use /remember quando quiser guardar algo.
"""


def show_memories(assistant: IasminAssistant) -> None:
    memories = assistant.memory.list_memories()
    if not memories:
        print("Ainda não há memórias salvas.")
        return
    print("\nMemórias confirmadas:")
    for item in memories:
        print(f"  [{item['id']}] ({item['category']}) {item['content']}")
    print()


def show_history(assistant: IasminAssistant) -> None:
    history = assistant.memory.recent_messages(
        assistant.conversation_id,
        limit=assistant.config.history_messages,
    )
    if not history:
        print("Ainda não há mensagens nesta conversa.")
        return

    print("\nHistórico recente enviado como contexto ao modelo:")
    for item in history:
        content = item["content"]
        if item["role"] == "assistant":
            content = strip_reasoning_tags(content)
            if not content:
                continue
        speaker = "Você" if item["role"] == "user" else "Iasmin"
        print(f"\n{speaker}: {content}")
    print()


def handle_command(command: str, assistant: IasminAssistant) -> bool:
    name, _, argument = command.partition(" ")
    argument = argument.strip()

    if name in {"/exit", "/quit", "/sair"}:
        print("Iasmin: Até mais! A conversa e as memórias confirmadas foram mantidas localmente.")
        return False

    if name == "/help":
        print(HELP_TEXT)
    elif name == "/new":
        conversation_id = assistant.new_conversation()
        print(f"Nova conversa iniciada (#{conversation_id}).")
    elif name == "/history":
        show_history(assistant)
    elif name in {"/memories", "/memory"}:
        show_memories(assistant)
    elif name == "/remember":
        if not argument:
            print("Uso: /remember [categoria:] texto")
            return True
        category = "geral"
        content = argument
        possible_category, separator, remainder = argument.partition(":")
        if separator and possible_category.strip().lower() in MEMORY_CATEGORIES:
            category = possible_category.strip().lower()
            content = remainder.strip()
        try:
            memory_id = assistant.memory.add_memory(content, category=category)
            print(f"Memória #{memory_id} salva localmente.")
        except ValueError as exc:
            print(f"Não consegui salvar: {exc}")
    elif name == "/forget":
        try:
            memory_id = int(argument)
            deleted = assistant.memory.delete_memory(memory_id)
            print("Memória apagada." if deleted else "Não encontrei esse ID.")
        except ValueError:
            print("Uso: /forget ID")
    elif name == "/edit":
        memory_id_text, separator, new_content = argument.partition("|")
        try:
            memory_id = int(memory_id_text.strip())
            if not separator or not new_content.strip():
                raise ValueError
            updated = assistant.memory.update_memory(memory_id, new_content)
            print("Memória atualizada." if updated else "Não encontrei esse ID.")
        except ValueError:
            print("Uso: /edit ID | novo texto")
    else:
        print("Comando não reconhecido. Digite /help.")
    return True


def main() -> int:
    try:
        config = load_config()
        assistant = IasminAssistant(config)
    except (ConfigError, OSError) as exc:
        print(f"Erro ao iniciar a Iasmin: {exc}")
        return 1

    print("Iasmin — protótipo local de conversa")
    print(f"API: {config.api_base_url}")
    print(f"Memória local: {config.database_path}")
    print(f"Conversa ativa: #{assistant.conversation_id}. O histórico é retomado entre sessões.")
    print("Digite /new para iniciar uma conversa limpa, /help para ver os comandos ou /exit para sair.\n")

    try:
        while True:
            try:
                user_text = input("Você: ").strip()
            except EOFError:
                print("\nEncerrando.")
                break
            if not user_text:
                continue
            if user_text.startswith("/"):
                if not handle_command(user_text, assistant):
                    break
                continue
            try:
                print("\nIasmin: ", end="", flush=True)
                answer = assistant.respond(
                    user_text,
                    on_token=lambda chunk: print(chunk, end="", flush=True),
                )
                print("\n")
            except (ProviderError, ValueError) as exc:
                print(f"\n\n[Não foi possível responder] {exc}\n")
    except KeyboardInterrupt:
        print("\nEncerrando. A memória local foi mantida.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
