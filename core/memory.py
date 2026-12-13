"""Persistência local de conversas e memórias explícitas usando SQLite."""

from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
from typing import Iterator


MEMORY_CATEGORIES = {"geral", "preferencia", "perfil", "projeto", "decisao"}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class MemoryStore:
    def __init__(self, database_path: Path):
        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(str(self.database_path), timeout=10)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("PRAGMA busy_timeout = 10000")
        try:
            yield connection
            connection.commit()
        finally:
            connection.close()

    def initialize(self) -> None:
        with self._connection() as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS conversations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    conversation_id INTEGER NOT NULL REFERENCES conversations(id) ON DELETE CASCADE,
                    role TEXT NOT NULL CHECK(role IN ('user', 'assistant')),
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS memories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    content TEXT NOT NULL,
                    source TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );

                CREATE INDEX IF NOT EXISTS idx_messages_conversation_id
                    ON messages(conversation_id, id);
                CREATE INDEX IF NOT EXISTS idx_memories_category
                    ON memories(category, id);
                """
            )

    def create_conversation(self, title: str = "Nova conversa") -> int:
        now = utc_now()
        with self._connection() as connection:
            cursor = connection.execute(
                "INSERT INTO conversations(title, created_at, updated_at) VALUES (?, ?, ?)",
                (title.strip()[:120] or "Nova conversa", now, now),
            )
            return int(cursor.lastrowid)

    def latest_conversation_id(self) -> int | None:
        with self._connection() as connection:
            row = connection.execute(
                "SELECT id FROM conversations ORDER BY updated_at DESC, id DESC LIMIT 1"
            ).fetchone()
            return int(row["id"]) if row else None

    def get_or_create_conversation(self) -> int:
        conversation_id = self.latest_conversation_id()
        return conversation_id if conversation_id is not None else self.create_conversation()

    def add_message(self, conversation_id: int, role: str, content: str) -> None:
        if role not in {"user", "assistant"}:
            raise ValueError("O papel da mensagem precisa ser user ou assistant.")
        content = content.strip()
        if not content:
            raise ValueError("A mensagem não pode ficar vazia.")
        if len(content) > 30000:
            raise ValueError("A mensagem excede o limite de 30.000 caracteres.")
        now = utc_now()
        with self._connection() as connection:
            connection.execute(
                "INSERT INTO messages(conversation_id, role, content, created_at) VALUES (?, ?, ?, ?)",
                (conversation_id, role, content, now),
            )
            connection.execute(
                "UPDATE conversations SET updated_at = ? WHERE id = ?",
                (now, conversation_id),
            )

    def recent_messages(self, conversation_id: int, limit: int = 12) -> list[dict]:
        limit = max(1, min(int(limit), 30))
        with self._connection() as connection:
            rows = connection.execute(
                """
                SELECT role, content, created_at FROM messages
                WHERE conversation_id = ?
                ORDER BY id DESC LIMIT ?
                """,
                (conversation_id, limit),
            ).fetchall()
        return [dict(row) for row in reversed(rows)]

    def conversation_messages(self, conversation_id: int) -> list[dict]:
        """Retorna todo o histórico em ordem, mantendo um prefixo estável para o cache do modelo."""
        with self._connection() as connection:
            rows = connection.execute(
                """
                SELECT role, content, created_at FROM messages
                WHERE conversation_id = ?
                ORDER BY id ASC
                """,
                (conversation_id,),
            ).fetchall()
        return [dict(row) for row in rows]

    def add_memory(self, content: str, category: str = "geral", source: str = "confirmada pelo usuário") -> int:
        category = category.strip().lower()
        content = content.strip()
        if category not in MEMORY_CATEGORIES:
            raise ValueError("Categoria inválida. Use: " + ", ".join(sorted(MEMORY_CATEGORIES)))
        if not content:
            raise ValueError("A memória não pode ficar vazia.")
        if len(content) > 2000:
            raise ValueError("Cada memória pode ter no máximo 2.000 caracteres.")
        now = utc_now()
        with self._connection() as connection:
            cursor = connection.execute(
                "INSERT INTO memories(category, content, source, created_at, updated_at) VALUES (?, ?, ?, ?, ?)",
                (category, content, source[:120], now, now),
            )
            return int(cursor.lastrowid)

    def list_memories(self, limit: int = 100) -> list[dict]:
        with self._connection() as connection:
            rows = connection.execute(
                """
                SELECT id, category, content, source, created_at, updated_at
                FROM memories ORDER BY id DESC LIMIT ?
                """,
                (max(1, min(int(limit), 200)),),
            ).fetchall()
        return [dict(row) for row in rows]

    def update_memory(self, memory_id: int, content: str) -> bool:
        content = content.strip()
        if not content:
            raise ValueError("A memória não pode ficar vazia.")
        if len(content) > 2000:
            raise ValueError("Cada memória pode ter no máximo 2.000 caracteres.")
        with self._connection() as connection:
            cursor = connection.execute(
                "UPDATE memories SET content = ?, updated_at = ? WHERE id = ?",
                (content, utc_now(), memory_id),
            )
            return cursor.rowcount > 0

    def delete_memory(self, memory_id: int) -> bool:
        with self._connection() as connection:
            cursor = connection.execute("DELETE FROM memories WHERE id = ?", (memory_id,))
            return cursor.rowcount > 0
