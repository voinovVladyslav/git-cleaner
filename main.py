#!/usr/bin/env python3

import curses

from app.git import Branch, delete_branches, get_branches


def _render_branches(
    window: curses.window,
    branches: list[Branch],
    selected: list[Branch],
):
    curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_BLACK, curses.COLOR_WHITE)
    curses.init_pair(4, curses.COLOR_RED, curses.COLOR_WHITE)

    for i, branch in enumerate(branches):
        if branch in selected:
            if branch.remote:
                window.addstr(i, 1, str(branch), curses.color_pair(4))
            else:
                window.addstr(i, 1, str(branch), curses.color_pair(3))
        if branch not in selected:
            if branch.remote:
                window.addstr(i, 1, str(branch), curses.color_pair(2))
            else:
                window.addstr(i, 1, str(branch), curses.color_pair(1))
    window.refresh()


def _render(window: curses.window, branches: list[Branch]) -> list[Branch]:
    window.clear()
    ch = ''
    cursor = 0

    selected: list[Branch] = []
    while True:
        _render_branches(window, branches, selected)
        window.move(cursor, 1)
        key = window.getch()
        ch = chr(key)

        if ch == 'j':
            cursor = min(cursor + 1, len(branches) - 1)
        elif ch == 'k':
            cursor = max(cursor - 1, 0)
        elif ch == ' ':
            branch = branches[cursor]
            if branch in selected:
                selected.remove(branch)
            else:
                selected.append(branch)
        elif ch == '\n':
            break

        elif ch == 'q':
            raise KeyboardInterrupt()

    return selected


def main() -> None:
    branches = [b for b in get_branches() if not b.current]
    if not branches:
        print('no branches found')
        return
    selected = curses.wrapper(
        lambda window: _render(
            window=window,
            branches=branches,
        )
    )
    deleted = delete_branches(selected)
    print('deleted:', deleted)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
