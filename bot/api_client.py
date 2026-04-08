import requests
from bot.config import (
    OPENLIBRARY_SEARCH_URL,
    OPENLIBRARY_COVERS_BASE_URL,
    OPENLIBRARY_SUBJECTS_BASE_URL,
)


def search_books(query: str, limit: int = 5):
    params = {"q": query, "limit": limit}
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
    if not olid:
        return "Обложка не найдена."
    return f"{OPENLIBRARY_COVERS_BASE_URL}{olid}-{size}.jpg"


def get_recommendations_by_genre(genre: str, limit: int = 5):
    url = f"{OPENLIBRARY_SUBJECTS_BASE_URL}{genre}.json"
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