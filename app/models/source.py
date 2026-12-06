from dataclasses import dataclass

from app.models.collection import Collection

@dataclass
class Source:
    name: str
    url: str
    source_type: str
    collection: Collection
    status: str = "Active"