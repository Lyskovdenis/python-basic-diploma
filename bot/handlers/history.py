from telegram import Update
from telegram.ext import ContextTypes

from ..database.history import save_command_to_history, get_last_commands


async def history_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "/history")

    records = get_last_commands(user_id=user_id, limit=10)

    if not records:
        await update.message.reply_text("История пуста.")
        return

    lines = []
    for record in records:
        time_str = record.created_at.strftime("%Y-%m-%d %H:%M:%S")
        lines.append(f"{time_str} — {record.command}")

    await update.message.reply_text("Последние 10 команд:\n" + "\n".join(lines))