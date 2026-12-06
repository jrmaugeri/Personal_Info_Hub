from dataclasses import dataclass


@dataclass
class Collection:
    name: str
    description: str
    priority: str
    color: str