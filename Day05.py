# aoc_template.py
import pathlib
import sys
from itertools import count
from operator import truediv


def parse(puzzle_input):
    """Parse input."""
    # Здесь нужно реализовать логику разбора
    return puzzle_input.strip().splitlines()


"""[*7] [*5] [bksp] [1->9] [0->2] [9] [7] [oct] [/2]"""
def press_buttons_test(button, screen):

    if button == "[*7]":
        return screen * 7
    elif button == "[*5]":
        return screen * 5
    elif button == "[bksp]":
        return screen // 10
    elif button == "[1->9]":
        return int(str(screen).replace('1', '9'))
    elif button == "[0->2]":
        return int(str(screen).replace('0', '2'))
    elif button == "[9]":
        return screen * 10 + 9
    elif button == "[7]":
        return screen * 10 + 7
    elif button == "[oct]":
        return int(f"{screen:o}")
    elif button == "[/2]":
        return screen // 2


"""[9] [*9] [/2] [1->9] [oct] [bksp]"""
def press_buttons_test2(button, screen):

    if button == "[9]":
        return screen * 10 + 9
    elif button == "[*9]":
        return screen * 9
    elif button == "[/2]":
        return screen // 2
    elif button == "[1->9]":
        return int(str(screen).replace('1', '9'))
    elif button == "[oct]":
        return int(f"{screen:o}")
    elif button == "[bksp]":
        return screen // 10

def part1(data):
    """Solve part 1."""
    buttons = data[0].split()
    results = set()
    # цикл по строкам
    for button in buttons:
        screen = 0
        results.add(press_buttons_test(button, screen))

    for button1 in buttons:
        screen1 = press_buttons_test(button1, 0)
        results.add(screen1)
        for button2 in buttons:
            screen2 = press_buttons_test(button2, screen1)
            results.add(screen2)
            for button3 in buttons:
                screen3 = press_buttons_test(button3, screen2)
                results.add(screen3)

    return sum(results)


def part2(data):
    """Solve part 2."""
    buttons = data[0].split()
    results = set()

    def recursive(screen):
        for button in buttons:
            new_screen = press_buttons_test(button, screen)
            if new_screen > 9999 or new_screen in results:
                continue
            else:
                results.add(new_screen)
                recursive(new_screen)

        return

    sys.setrecursionlimit(10000)
    results.add(0)
    recursive(0)


    return sum(results)


def solve(puzzle_input):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_input)
    solution1 = part1(data)
    solution2 = part2(data)
    return solution1, solution2


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(f"{path}:")
        puzzle_input = pathlib.Path(path).read_text().strip()
        solutions = solve(puzzle_input)
        print("\n".join(str(solution) for solution in solutions))