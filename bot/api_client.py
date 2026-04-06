import requests
from .config import OPENLIBRARY_SEARCH_URL, OPENLIBRARY_COVERS_URL

SUBJECT_URL = "https://openlibrary.org/subjects/{subject}.json"


def search_books(query: str, limit: int = 5):
    """
    Поиск книг по названию/автору.
    Endpoint 1: Search API OpenLibrary.
    """
    params = {
        "q": query,
        "limit": limit
    }
    response = requests.get(OPENLIBRARY_SEARCH_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    docs = data.get("docs", [])
    results = []

    for doc in docs:
        title = doc.get("title") or "Без названия"
        author = ", ".join(doc.get("author_name", [])) if doc.get("author_name") else "Автор не указан"
        first_year = doc.get("first_publish_year", "—")
        olid = doc.get("cover_edition_key") or (doc.get("edition_key")[0] if doc.get("edition_key") else None)
        results.append(
            {
                "title": title,
                "author": author,
                "year": first_year,
                "olid": olid,
            }
        )
    return results


def get_cover_url(olid: str, size: str = "M") -> str:
    """
    Получение ссылки на обложку книги.
    Endpoint 2: Covers API OpenLibrary.
    Пример: https://covers.openlibrary.org/b/olid/OL12345M-M.jpg
    """
    if not olid:
        return "Обложка не найдена."
    return f"{OPENLIBRARY_COVERS_URL}{olid}-{size}.jpg"


def get_recommendations_by_genre(genre: str, limit: int = 5):
    """
    Рекомендации по жанру (subject) через OpenLibrary Subjects API.
    Примеры жанров: fantasy, science_fiction, romance, horror, history и т.п.
    """
    url = SUBJECT_URL.format(subject=genre)
    params = {"limit": limit}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    works = data.get("works", [])
    results = []

    for work in works[:limit]:
        title = work.get("title") or "Без названия"
        authors = [a.get("name") for a in work.get("authors", []) if a.get("name")]
        author = ", ".join(authors) if authors else "Автор не указан"
        year = work.get("first_publish_year", "—")
        cover_id = work.get("cover_edition_key") or None
        results.append(
            {
                "title": title,
                "author": author,
                "year": year,
                "olid": cover_id,
            }
        )

    return results