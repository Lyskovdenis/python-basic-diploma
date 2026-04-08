import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(BASE_DIR, ".env")
load_dotenv(env_path)

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

# Базовые URL внешних сервисов (OpenLibrary)
OPENLIBRARY_SEARCH_URL = os.getenv(
    "OPENLIBRARY_SEARCH_URL",
    "https://openlibrary.org/search.json",
)
OPENLIBRARY_COVERS_BASE_URL = os.getenv(
    "OPENLIBRARY_COVERS_URL",
    "https://covers.openlibrary.org/b/olid/",
)
OPENLIBRARY_SUBJECTS_BASE_URL = os.getenv(
    "OPENLIBRARY_SUBJECTS_URL",
    "https://openlibrary.org/subjects/",
)

if not TELEGRAM_TOKEN:
    raise RuntimeError("TELEGRAM_TOKEN is not set in .env")