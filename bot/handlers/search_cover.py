from telegram import Update
from telegram.ext import ContextTypes

from ..api_client import search_books, get_cover_url
from ..database.history import save_command_to_history


async def search_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "/search")

    if not context.args:
        await update.message.reply_text("Использование: /search <название или автор книги>")
        return

    query = " ".join(context.args)
    books = search_books(query)

    if not books:
        await update.message.reply_text("Ничего не найдено по вашему запросу.")
        return

    lines = []
    for book in books:
        line = f"📖 {book['title']} — {book['author']} ({book['year']})"
        if book["olid"]:
            line += f"\nOLID: {book['olid']}"
        lines.append(line)

    await update.message.reply_text("\n\n".join(lines))


async def cover_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "/cover")

    if not context.args:
        await update.message.reply_text("Использование: /cover <OLID>")
        return

    olid = context.args[0]
    cover_url = get_cover_url(olid)

    if cover_url.startswith("http"):
        await update.message.reply_text(f"Обложка книги: {cover_url}")
    else:
        await update.message.reply_text(cover_url)