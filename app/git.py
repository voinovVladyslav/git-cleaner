import subprocess

from app.models import Branch


def parse_branch(line: bytes) -> Branch:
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
    return [parse_branch(line) for line in result.stdout.splitlines()]


def delete_branch(branch: Branch) -> bool:
    flag = '-dr' if branch.remote else '-d'
    command = ['git', 'branch', flag, branch.name]
    try:
        subprocess.run(
            command,
            check=True,
        )
        return True
    except Exception:
        return False


def delete_branches(branches: list[Branch]) -> int:
    count = 0
    for b in branches:
        count += delete_branch(b)
    return count
