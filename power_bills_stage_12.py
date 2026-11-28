# === Stage 12: Теги ===
# Project: PowerBills
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Tag:
    name: str
    count: int = 0


@dataclass
class Ledger:
    tags: Dict[str, Tag] = field(default_factory=dict)

    def add(self, tag_name: str) -> None:
        self.tags[tag_name] = Tag(name=tag_name)

    def remove(self, tag_name: str) -> None:
        if tag_name in self.tags:
            del self.tags[tag_name]

    def find(self, tag_name: str) -> List[Tag]:
        return [t for t in self.tags.values() if t.name == tag_name]
