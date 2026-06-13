#!/usr/bin/env python3
"""
Goal:
1. get all existing branches (including remote) for current repo
2. allow user to select which branches to remove, which to keep
    2.1 select via space, j/k for up/down movements
    2.2 do not show main/master
3. remove branches
"""

import subprocess
import sys
import termios
import tty

from app.models import Branch, Selectable

ESC = '\033'
CSI = f'{ESC}['  # ] this needed to fix vim autoidentation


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


def get_input():
    file_descriptor = sys.stdin.fileno()
    old_file_descriptor = termios.tcgetattr(file_descriptor)
    try:
        tty.setraw(file_descriptor)
        return sys.stdin.read(1)
    finally:
        termios.tcsetattr(
            file_descriptor, termios.TCSADRAIN, old_file_descriptor
        )


def get_branches() -> list[Branch]:
    result = subprocess.run(
        ['git', 'branch', '-aq'],
        capture_output=True,
        check=True,
    )
    return [_parse_branch(line) for line in result.stdout.splitlines()]


def get_branches_2() -> list[Branch]:
    return [
        _parse_branch(b'remotes/origin/main'),
        _parse_branch(b'remotes/orig/ghefjoi'),
        _parse_branch(b'feature/single'),
        _parse_branch(b'feature/second'),
        _parse_branch(b'feature/third'),
        _parse_branch(b'feature/outbound'),
        _parse_branch(b'fix/flickering'),
        _parse_branch(b'fix/calendar'),
        _parse_branch(b'fix/insert-mode'),
        _parse_branch(b'fix/users-hi-five'),
        _parse_branch(b'bug/payments'),
        _parse_branch(b'temp'),
        _parse_branch(b'jusnk'),
    ]


def clear() -> None:
    sys.stdout.write(f'{CSI}2J\033[H')  # ]
    sys.stdout.flush()


def draw(options: list[Selectable], active: int) -> None:
    for i, o in enumerate(options):
        prefix = '-'
        if o.selected:
            prefix = '+'
        current = '*' if active == i else ' '
        sys.stdout.write(f'{current} {prefix} {o.value}\n')
    sys.stdout.flush()


def move_cursor(row: int, col: int) -> None:
    sys.stdout.write(f'{CSI}{row};{col}H')


def hide_cursor():
    sys.stdout.write(f'{CSI}?25l')


def show_cursor():
    sys.stdout.write(f'{CSI}?25h')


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


def delete_branches_2(branches: list[Branch]) -> int:
    return 0


def main():
    branches = get_branches_2()
    options = [Selectable(b) for b in branches if not b.current]
    if not options:
        sys.stdout.write('no available branches for deletion\n')
        return
    cursor = 0
    hide_cursor()
    try:
        while True:
            clear()
            draw(options, cursor)
            x = get_input()
            if x == '\x03':  # <C-C>
                return
            if x == '\r':
                break
            if x == 'j':
                cursor = min(cursor + 1, len(options) - 1)
            if x == 'k':
                cursor = max(cursor - 1, 0)
            if x == ' ':
                options[cursor].selected = not options[cursor].selected
        total = delete_branches_2([o.value for o in options if o.selected])
        sys.stdout.write(f'removed: {total}\n')
    finally:
        show_cursor()
        sys.stdout.flush()


if __name__ == '__main__':
    main()
