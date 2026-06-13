from dataclasses import dataclass


@dataclass
class Branch:
    name: str
    remote: bool = False
    current: bool = False


@dataclass
class Selectable:
    value: Branch
    selected: bool = False
