"""
Goal:
1. get all existing branches (including remote) for current repo
2. allow user to select which branches to remove, which to keep
    2.1 select via space, j/k for up/down movements
    2.2 do not show main/master
3. remove branches
"""

import subprocess
from dataclasses import dataclass


@dataclass
class Branch:
    name: str
    remote: bool = False
    current: bool = False


def _parse_branch(line: bytes) -> Branch:
    name = line.decode().strip().split(' ')[-1]
    remote = False
    if name.startswith('remotes/'):
        name = name.removeprefix('remotes/')
        remote = True
    return Branch(
        name=name,
        remote=remote,
        current=b'*' in line,
    )


def get_branches() -> list[Branch]:
    result = subprocess.run(
        ['git', 'branch', '-aq'],
        capture_output=True,
        check=True,
    )
    return [_parse_branch(line) for line in result.stdout.splitlines()]


def main():
    branches = get_branches()
    for b in branches:
        print(b)


if __name__ == '__main__':
    main()
