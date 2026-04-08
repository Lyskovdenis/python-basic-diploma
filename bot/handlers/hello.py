from telegram import Update
from telegram.ext import ContextTypes

from ..database.history import save_command_to_history


async def hello_world_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "/hello_world")

    await update.message.reply_text("Hello, world! 👋 Я книжный бот.")


async def text_hello_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    save_command_to_history(user_id, "text:Привет")

    await update.message.reply_text("Привет! Напиши /search <запрос>, чтобы найти книгу.")