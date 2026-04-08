from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
)

from bot.config import TELEGRAM_TOKEN
from .handlers import (
    start_handler,
    help_handler,
    search_handler,
    cover_handler,
    history_handler,
    hello_world_handler,
    text_hello_handler,
    recommend_handler,
)
from .database.history import init_db


def main():
    init_db()

    application = (
        ApplicationBuilder()
        .token(TELEGRAM_TOKEN)
        .build()
    )

    application.add_handler(CommandHandler("start", start_handler))
    application.add_handler(CommandHandler("help", help_handler))
    application.add_handler(CommandHandler("search", search_handler))
    application.add_handler(CommandHandler("cover", cover_handler))
    application.add_handler(CommandHandler("history", history_handler))
    application.add_handler(CommandHandler("hello_world", hello_world_handler))
    application.add_handler(CommandHandler("recommend", recommend_handler))

    application.add_handler(
        MessageHandler(
            filters.TEXT & filters.Regex(r"^(Привет|привет)$"),
            text_hello_handler,
        )
    )

    application.run_polling()


if __name__ == "__main__":
    main()