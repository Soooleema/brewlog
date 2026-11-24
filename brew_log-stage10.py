# === Stage 10: Теги ===
# Project: BrewLog
from dataclasses import dataclass, field
from typing import Dict, List, Optional

TAG_KEY = "tags"


@dataclass
class Brew:
    name: str
    style: str
    volume: float
    date: str
    tags: List[str] = field(default_factory=list)


class BrewStore:
    def __init__(self):
        self._brews: Dict[str, Brew] = {}

    def add(self, brew: Brew) -> None:
        self._brews[brew.name] = brew

    def get(self, name: str) -> Optional[Brew]:
        return self._brews.get(name)

    def delete(self, name: str) -> bool:
        return self._brews.pop(name, None) is not None

    def tag(self, name: str, tag: str) -> None:
        brew = self._brews.get(name)
        if brew and tag not in brew.tags:
            brew.tags.append(tag)

    def untag(self, name: str, tag: str) -> bool:
        brew = self._brews.get(name)
        if brew and tag in brew.tags:
            brew.tags.remove(tag)
            return True
        return False

    def find_by_tag(self, tag: str) -> List[Brew]:
        return [b for b in self._brews.values() if tag in b.tags]


def demo() -> None:
    store = BrewStore()
    store.add(Brew("IPA", "IPA", 20.0, "2024-05-01"))
    store.add(Brew("Stout", "Stout", 25.0, "2024-05-02"))
    store.tag("IPA", "hoppy")
    store.tag("IPA", "bitter")
    store.tag("Stout", "hoppy")
    store.untag("IPA", "hoppy")
    print("By hoppy:", [b.name for b in store.find_by_tag("hoppy")])
    print("IPA tags:", store.get("IPA").tags)
    print("IPA removed:", store.delete("IPA"))
    print("IPA tags after:", store.get("IPA").tags)
