from dataclasses import dataclass
from datetime import datetime

from app.models.source import Source


@dataclass
class Article:
    title: str
    url: str
    source: Source
    summary: str = ""
    content: str = ""
    discovered_date: str | None = None
    published_date: str | None = None
    read: bool = False