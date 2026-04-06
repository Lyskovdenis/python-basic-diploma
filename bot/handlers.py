from datetime import datetime
from telegram import Update
from telegram.ext import ContextTypes

from .api_client import search_books, get_cover_url, get_recommendations_by_genre
from .models import CommandHistory


def save_command_to_history(user_id: int, command: str):
    CommandHistory.create(
        user_id=user_id,
        command=command,
        created_at=datetime.utcnow()
    )


async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "/start")

    text = (
        "Привет! Я бот «Книги, аудиокниги. Поиск и рекомендации».\n"
        "Доступные команды:\n"
        "/search <запрос> — поиск книг\n"
        "/cover <OLID> — получить ссылку на обложку книги\n"
        "/recommend <genre> — рекомендации по жанру\n"
        "/history — последние 10 команд\n"
        "/hello_world — сказать привет 🙂"
    )
    await update.message.reply_text(text)


async def help_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "/help")

    text = (
        "Подсказка по командам:\n"
        "/search Гарри Поттер\n"
        "/cover OL12345M\n"
        "/recommend fantasy\n"
        "/history\n"
        "/hello_world или просто напиши «Привет»."
    )
    await update.message.reply_text(text)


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


async def history_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "/history")

    query = (
        CommandHistory
        .select()
        .where(CommandHistory.user_id == user_id)
        .order_by(CommandHistory.created_at.desc())
        .limit(10)
    )

    records = list(query)
    if not records:
        await update.message.reply_text("История пуста.")
        return

    lines = []
    for record in records:
        time_str = record.created_at.strftime("%Y-%m-%d %H:%M:%S")
        lines.append(f"{time_str} — {record.command}")

    await update.message.reply_text("Последние 10 команд:\n" + "\n".join(lines))


async def hello_world_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "/hello_world")
    await update.message.reply_text("Hello, world! 👋 Я книжный бот.")


async def text_hello_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "text:Привет")

    await update.message.reply_text("Привет! Напиши /search <запрос>, чтобы найти книгу.")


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
