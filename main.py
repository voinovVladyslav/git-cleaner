import curses
import logging

logger = logging.getLogger()
logger.addHandler(logging.FileHandler('logs.log'))
logger.setLevel(logging.DEBUG)

BRANCHES = [
    'remotes/origin/main',
    'remotes/orig/ghefjoi',
    'feature/single',
    'feature/second',
    'feature/third',
    'feature/outbound',
    'fix/flickering',
    'fix/calendar',
    'fix/insert-mode',
    'fix/users-hi-five',
    'bug/payments',
    'temp',
    'jusnk',
]


def _render_branches(window: curses.window, selected: list[str]):
    for i, branch in enumerate(BRANCHES):
        if branch in selected:
            window.addstr(i, 1, 's')
        else:
            window.addstr(i, 1, ' ')
        window.addstr(i, 3, branch)
    window.refresh()


def main(window: curses.window) -> None:
    window.clear()
    ch = ''
    cursor = 0

    selected: list[str] = []
    while True:
        _render_branches(window, selected)
        window.move(cursor, 1)
        ch = chr(window.getch())
        if ch == 'j':
            cursor = min(cursor + 1, len(BRANCHES) - 1)
        elif ch == 'k':
            cursor = max(cursor - 1, 0)
        elif ch == ' ':
            branch = BRANCHES[cursor]
            if branch in selected:
                selected.remove(branch)
            else:
                selected.append(branch)




if __name__ == '__main__':
    curses.wrapper(main)
