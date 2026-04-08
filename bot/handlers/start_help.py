from telegram import Update
from telegram.ext import ContextTypes
from ..database.history import save_command_to_history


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