# Telegram-бот «Книги, аудиокниги. Поиск и рекомендации»

Учебный Telegram-бот на Python для поиска книг по названию/автору и получения рекомендаций по жанрам на основе OpenLibrary API. [web:9]

## Функциональность

- Поиск книг по названию или автору через `/search <запрос>`.
- Получение ссылки на обложку книги по `OLID` через `/cover <OLID>`.
- Рекомендации книг по жанру (subject) через `/recommend <genre>`, например `fantasy`, `science_fiction`, `history`. [web:21]
- История последних 10 команд пользователя через `/history` (SQLite + Peewee).
- Обработка команды `/hello_world` и текстового сообщения «Привет».

## Технологии

- Python 3.12+
- `python-telegram-bot==20.7` — работа с Telegram Bot API (async‑подход). [web:53]
- `requests` — HTTP-запросы к OpenLibrary API. [web:9][web:6]
- `peewee` + SQLite — хранение истории команд.
- `python-dotenv` — загрузка конфигурации из `.env`.

## Установка и запуск

1. Клонировать репозиторий:

   ```bash
   git clone <url-репозитория>
   cd python_basic_diploma
   ```

2. Создать и активировать виртуальное окружение (опционально):

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux / macOS
   # source venv/bin/activate
   ```

3. Установить зависимости:

   ```bash
   pip install -r requirements.txt
   ```

4. Настроить переменные окружения:

   - Скопировать `.env.template` в `.env` (или создать вручную):

     ```bash
     cp .env.template .env  # Linux/macOS
     # или вручную на Windows
     ```

   - Заполнить `TELEGRAM_TOKEN` и, при необходимости, переопределить URL’ы API:

     ```env
     TELEGRAM_TOKEN=1234567890:ABCDEF_ВАШ_ТОКЕН
     OPENLIBRARY_SEARCH_URL=https://openlibrary.org/search.json
     OPENLIBRARY_COVERS_URL=https://covers.openlibrary.org/b/olid/
     OPENLIBRARY_SUBJECTS_URL=https://openlibrary.org/subjects/
     ```

5. Запустить бота:

   ```bash
   python -m bot.main
   ```

## Основные команды бота

- `/start` — приветствие и список команд.
- `/help` — краткая справка.
- `/search <запрос>` — поиск книг по названию/автору.
- `/cover <OLID>` — ссылка на обложку книги.
- `/recommend <genre>` — рекомендации по жанру (subjects API).
- `/history` — последние 10 команд пользователя.
- `/hello_world` — тестовая команда.
- Текст `Привет` — бот отвечает приветствием и предлагает поиск.

## Структура проекта

```text
python_basic_diploma/
├─ bot/
│  ├─ __init__.py
│  ├─ config.py
│  ├─ main.py
│  ├─ api_client.py
│  ├─ handlers/
│  │  ├─ __init__.py
│  │  ├─ start_help.py
│  │  ├─ search_cover.py
│  │  ├─ recommend.py
│  │  ├─ hello.py
│  │  ├─ history.py
│  ├─ database/
│  │  ├─ __init__.py
│  │  ├─ db.py
│  │  ├─ models.py
│  │  ├─ history.py
├─ .env.template
├─ .gitignore
├─ requirements.txt
├─ README.md
```

- Пакет `bot.handlers` содержит отдельный модуль для каждой группы хендлеров, что упрощает поддержку проекта.
- Пакет `bot.database` инкапсулирует работу с БД: соединение, модели и функции для истории.

## Внешние онлайн-сервисы и API

Бот использует [OpenLibrary](https://openlibrary.org/developers/api) как источник данных о книгах. [web:9][web:57]

### 1. Search API

Базовый URL: `https://openlibrary.org/search.json` [web:6]

Пример запроса:

```text
GET https://openlibrary.org/search.json?q=harry+potter&limit=5
```

Фрагмент ответа (JSON):

```json
{
  "numFound": 1234,
  "start": 0,
  "docs": [
    {
      "title": "Harry Potter and the Philosopher's Stone",
      "author_name": ["J. K. Rowling"],
      "first_publish_year": 1997,
      "cover_edition_key": "OL1234567M",
      "edition_key": ["OL1234567M", "OL7654321M"]
    }
  ]
}
```

Бот использует поля:

- `title` — название книги  
- `author_name` — список авторов  
- `first_publish_year` — год первой публикации  
- `cover_edition_key` или `edition_key[0]` — для построения ссылки на обложку  

### 2. Covers API

Базовый URL: `https://covers.openlibrary.org/b/olid/` [web:54]

Формат ссылки:

```text
https://covers.openlibrary.org/b/olid/<OLID>-M.jpg
```

где `<OLID>` — значение `cover_edition_key` из Search/Subjects API.

Примеры размеров: `S`, `M`, `L`.

### 3. Subjects API (рекомендации по жанрам)

Базовый URL: `https://openlibrary.org/subjects/` [web:21]

Пример запроса:

```text
GET https://openlibrary.org/subjects/fantasy.json?limit=5
```

Фрагмент ответа:

```json
{
  "name": "fantasy",
  "work_count": 12345,
  "works": [
    {
      "title": "The Hobbit",
      "authors": [{"name": "J. R. R. Tolkien"}],
      "first_publish_year": 1937,
      "cover_edition_key": "OL7654321M"
    }
  ]
}
```

Бот использует поля:

- `works[]` — список произведений по жанру  
- `title` — название  
- `authors[].name` — авторы  
- `first_publish_year` — год  
- `cover_edition_key` — для обложки через Covers API  

## Примечания

- Файл `.env` не добавляется в репозиторий и содержит только секретные значения (например, токен бота).
- Для развёртывания на другом сервере достаточно создать `.env` по образцу `.env.template` и установить зависимости.