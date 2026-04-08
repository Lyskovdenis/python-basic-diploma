from telegram import Update
from telegram.ext import ContextTypes

from ..api_client import get_recommendations_by_genre
from ..database.history import save_command_to_history


async def recommend_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "/recommend")

    if not context.args:
        await update.message.reply_text(
            "Использование: /recommend <жанр на английском>\n"
            "Примеры: /recommend fantasy, /recommend science_fiction, /recommend history"
        )
        return

    genre = context.args[0]
    books = get_recommendations_by_genre(genre, limit=5)

    if not books:
        await update.message.reply_text("Не удалось найти рекомендации по этому жанру.")
        return

    lines = [f"Рекомендации по жанру: {genre}"]
    for book in books:
        line = f"📚 {book['title']} — {book['author']} ({book['year']})"
        if book["olid"]:
            line += f"\nOLID: {book['olid']}"
        lines.append(line)

    await update.message.reply_text("\n\n".join(lines))