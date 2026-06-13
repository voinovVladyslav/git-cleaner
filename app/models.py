from dataclasses import dataclass


@dataclass
class Branch:
    name: str
    remote: bool = False
    current: bool = False

    def __str__(self) -> str:
        return self.name


