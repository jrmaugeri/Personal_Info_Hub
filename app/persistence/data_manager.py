import json
import logging
from pathlib import Path
from typing import Any, Iterable

from app.models import collection
from app.models.collection import Collection
from app.models.source import Source
from app.models.article import Article

DATA_DIR = Path("data")

DATA_DIR.mkdir(exist_ok=True)


def _write_json(path: Path, data: list[dict[str, Any]]) -> None:
    serialized = json.dumps(data, indent=4)
    temporary_path = path.with_name(f".{path.name}.tmp")
    temporary_path.write_text(serialized + "\n", encoding="utf-8")
    temporary_path.replace(path)


def _read_json(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []

    content = path.read_text(encoding="utf-8")
    if not content.strip():
        logging.warning(
            "Data file %s is empty; repairing it as an empty JSON array.",
            path
        )
        _write_json(path, [])
        return []

    try:
        data = json.loads(content)
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON in {path}: {error}") from error

    if not isinstance(data, list) or not all(
        isinstance(item, dict) for item in data
    ):
        raise ValueError(f"Expected a JSON array of objects in {path}.")

    return data


def save_collections(collections: Iterable[Collection]) -> None:

    data = []

    for collection in collections:

        data.append(
            {
                "name": collection.name,
                "description": collection.description,
                "priority": collection.priority,
                "color": collection.color
            }
        )

    _write_json(DATA_DIR / "collections.json", data)


def load_collections() -> list[Collection]:
    path = DATA_DIR / "collections.json"
    data = _read_json(path)

    try:
        return [Collection(**item) for item in data]
    except TypeError as error:
        raise ValueError(f"Invalid collection record in {path}: {error}") from error


def save_sources(sources: Iterable[Source]) -> None:

    data = []

    for source in sources:

        data.append(
            {
                "name": source.name,
                "url": source.url,
                "source_type": source.source_type,
                "collection": source.collection.name,
                "status": source.status
            }
        )

    _write_json(DATA_DIR / "sources.json", data)


def load_sources(collections: Iterable[Collection]) -> list[Source]:
    path = DATA_DIR / "sources.json"
    data = _read_json(path)
    collections_by_name = {collection.name: collection for collection in collections}
    sources = []

    for index, item in enumerate(data):
        collection_name = item.get("collection")
        if not isinstance(collection_name, str):
            raise ValueError(
                f"Source record {index} in {path} must reference a collection name."
            )

        collection = collections_by_name.get(collection_name)
        if collection is None:
            raise ValueError(
                f"Source record {index} in {path} references unknown collection "
                f"{collection_name!r}."
            )

        source_data = {**item, "collection": collection}
        try:
            sources.append(Source(**source_data))
        except TypeError as error:
            raise ValueError(
                f"Invalid source record {index} in {path}: {error}"
            ) from error

    return sources



def save_articles(articles: Iterable[Article]) -> None:

    data = []

    for article in articles:

        data.append(
            {
                "title": article.title,
                "url": article.url,
                "source": article.source.name,
                "summary": article.summary,
                "content": article.content,
                "discovered_date": article.discovered_date,
                "published_date": article.published_date,
                "read": article.read
            }
        )

    _write_json(DATA_DIR / "articles.json", data)


def load_articles(sources: Iterable[Source]) -> list[Article]:
    path = DATA_DIR / "articles.json"
    data = _read_json(path)
    sources_by_name = {source.name: source for source in sources}
    articles = []

    for index, item in enumerate(data):
        source_name = item.get("source")
        if not isinstance(source_name, str):
            raise ValueError(
                f"Article record {index} in {path} must reference a source name."
            )

        source = sources_by_name.get(source_name)
        if source is None:
            raise ValueError(
                f"Article record {index} in {path} references unknown source "
                f"{source_name!r}."
            )

        article_data = {**item, "source": source}
        try:
            articles.append(Article(**article_data))
        except TypeError as error:
            raise ValueError(
                f"Invalid article record {index} in {path}: {error}"
            ) from error

    return articles

