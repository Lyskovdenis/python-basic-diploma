from typing import List
from datetime import datetime

from .models import CommandHistory


def init_db():
    from .db import db
    db.connect(reuse_if_open=True)
    db.create_tables([CommandHistory])


def save_command_to_history(user_id: int, command: str) -> None:
    CommandHistory.create(
        user_id=user_id,
        command=command,
        created_at=datetime.utcnow()
    )


def get_last_commands(user_id: int, limit: int = 10) -> List[CommandHistory]:
    query = (
        CommandHistory
        .select()
        .where(CommandHistory.user_id == user_id)
        .order_by(CommandHistory.created_at.desc())
        .limit(limit)
    )
    return list(query)