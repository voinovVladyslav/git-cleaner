import curses
import logging
import random
import string
import time

logger = logging.getLogger()
logger.addHandler(logging.FileHandler('logs.log'))
logger.setLevel(logging.DEBUG)


def get_rand_coords(rows: int, cols: int) -> tuple[int, int]:
    return random.randint(0, rows - 1), random.randint(0, cols - 1)


def get_rand_char() -> str:
    return random.choice(string.ascii_lowercase + ' ')


def main(window: curses.window) -> None:
    curses.curs_set(0)
    window.clear()
    rows, cols = window.getmaxyx()
    logger.info('getmaxyx: %s, %s', rows, cols)
    while True:
        time.sleep(0.001)
        x, y = get_rand_coords(rows, cols)
        char = get_rand_char()
        logger.info('window.addstr(%s, %s, %s)', x, y, char)
        try:
            window.addstr(x, y, char)
        except curses.error:
            pass
        window.refresh()


if __name__ == '__main__':
    curses.wrapper(main)
