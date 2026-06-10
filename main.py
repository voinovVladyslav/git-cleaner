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
from dataclasses import dataclass

ESC = '\033'
CSI = f'{ESC}['  # ] this needed to fix vim autoidentation


@dataclass
class Branch:
    name: str
    remote: bool = False
    current: bool = False


@dataclass
class Selected:
    value: str
    selected: bool = False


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


def clear() -> None:
    sys.stdout.write(f'{CSI}2J\033[H')  # ]
    sys.stdout.flush()


def draw(options: list[Selected], active: int) -> None:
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


def main():
    options = [
        Selected('first option'),
        Selected('second option'),
        Selected('third option'),
    ]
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
        sys.stdout.write('done\n')
    finally:
        show_cursor()
        sys.stdout.flush()


if __name__ == '__main__':
    main()
