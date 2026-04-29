#!/usr/bin/env python3
"""
Terminal Snake Game
Usage: python3 snake_game.py
Controls: Arrow keys or WASD to move, Q to quit, R to restart
"""

import curses
import random
import time
from collections import deque


def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(1)
    stdscr.timeout(100)
    stdscr.keypad(True)

    sh, sw = stdscr.getmaxyx()
    if sh < 10 or sw < 20:
        raise RuntimeError("Terminal window too small. Please resize.")

    def new_game():
        snake = deque([(sh // 2, sw // 2)])
        direction = (0, 1)
        score = 0
        food = None
        return snake, direction, score, food

    snake, direction, score, food = new_game()

    def place_food():
        while True:
            fy = random.randint(1, sh - 3)
            fx = random.randint(1, sw - 3)
            if (fy, fx) not in snake:
                return fy, fx

    food = place_food()
    game_over = False

    while True:
        key = stdscr.getch()

        if key == ord('q') or key == ord('Q'):
            break

        if game_over:
            if key == ord('r') or key == ord('R'):
                snake, direction, score, food = new_game()
                food = place_food()
                game_over = False
                stdscr.clear()
            continue

        if key in (curses.KEY_UP, ord('w'), ord('W')) and direction != (1, 0):
            direction = (-1, 0)
        elif key in (curses.KEY_DOWN, ord('s'), ord('S')) and direction != (-1, 0):
            direction = (1, 0)
        elif key in (curses.KEY_LEFT, ord('a'), ord('A')) and direction != (0, 1):
            direction = (0, -1)
        elif key in (curses.KEY_RIGHT, ord('d'), ord('D')) and direction != (0, -1):
            direction = (0, 1)

        head_y, head_x = snake[0]
        dy, dx = direction
        new_head = (head_y + dy, head_x + dx)

        if (
            new_head[0] <= 0
            or new_head[0] >= sh - 2
            or new_head[1] <= 0
            or new_head[1] >= sw - 2
            or new_head in snake
        ):
            game_over = True
            msg = "Game Over! Score: {}".format(score)
            hint = "Press R to restart or Q to quit"
            stdscr.addstr(sh // 2 - 1, max(0, (sw - len(msg)) // 2), msg)
            stdscr.addstr(sh // 2 + 1, max(0, (sw - len(hint)) // 2), hint)
            stdscr.noutrefresh()
            curses.doupdate()
            continue

        snake.appendleft(new_head)

        if new_head == food:
            score += 10
            food = place_food()
        else:
            snake.pop()

        stdscr.clear()
        # Draw border
        for x in range(sw - 1):
            stdscr.addch(0, x, '#')
            stdscr.addch(sh - 2, x, '#')
        for y in range(sh - 1):
            stdscr.addch(y, 0, '#')
            stdscr.addch(y, sw - 2, '#')

        # Draw food
        stdscr.addch(food[0], food[1], '*')

        # Draw snake
        for idx, (y, x) in enumerate(snake):
            ch = '@' if idx == 0 else 'o'
            stdscr.addch(y, x, ch)

        # Draw score
        score_str = " Score: {} ".format(score)
        stdscr.addstr(0, 2, score_str)

        stdscr.refresh()
        time.sleep(0.08)


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except RuntimeError as e:
        print(e)
    except KeyboardInterrupt:
        pass
