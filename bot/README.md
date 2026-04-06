# Telegram-бот «Книги, аудиокниги. Поиск и рекомендации»

Учебный Telegram-бот на Python для поиска книг по названию/автору и получения рекомендаций по жанрам на основе OpenLibrary API. [web:6][web:9][web:12]

## Функциональность

- Поиск книг по названию или автору через `/search <запрос>`.
- Получение ссылки на обложку книги по `OLID` через `/cover <OLID>`.
- Рекомендации книг по жанру (subject) через `/recommend <genre>`, например `fantasy`, `science_fiction`, `history`. [web:12]
- История последних 10 команд пользователя через `/history` (SQLite + Peewee).
- Обработка команды `/hello_world` и текстового сообщения «Привет».

## Технологии

- Python 3.10+
- [python-telegram-bot 13.x](https://github.com/python-telegram-bot/python-telegram-bot) — работа с Telegram Bot API. [web:7]
- `requests` — HTTP-запросы к OpenLibrary API. [web:6][web:9][web:12]
- `peewee` + SQLite — хранение истории команд. [web:1][web:4]
- `python-dotenv` — загрузка конфигурации из `.env`. [web:13]

## Установка и запуск

1. Клонировать репозиторий:

   ```bash
   git clone https://gitlab.skillbox.ru/denis_lyskov/python_basic_diploma
   cd books_bot
2. Создать и активировать виртуальное окружение (опционально):
    venv\Scripts\activate
3. Установить зависимости:
    pip install -r requirements.txt
4. Настроить переменные окружения:
    
    Скопировать .env.template в .env:
    

    cp .env.template .env
    Заполнить TELEGRAM_TOKEN:
    
    text
    TELEGRAM_TOKEN=1234567890:ABCDEF_ВАШ_ТОКЕН
5. Запустить бота:
    python -m bot.main