# aoc_template.py
import pathlib
import sys
from itertools import count


def parse(puzzle_input):
    """Parse input."""
    # Здесь нужно реализовать логику разбора
    return puzzle_input.strip().splitlines()


def part1(data):
    """Solve part 1."""
    last_index = len(data) - 1
    c = 0
    # цикл по строкам
    for row in range(last_index):

        # цикл по колонкам от первой до предпоследней клеткм
        for col in range(last_index):
            # вычислить максимальный размер квадрата = мин(в ширину, в высоту) = мин(шир - колонка, высота - строка)
            max_size = min(last_index - row, last_index - col)
            # цикл перебрать все возможные размеры квадратов от 1 до макс
            for size in range(1, max_size + 1):
                # если в всех углах деревья, то счёт += 1
                if (data[row][col] == "#" and
                    data[row][col + size] == "#" and
                    data[row + size][col] == "#" and
                    data[row + size][col + size] == "#"):
                    c += 1

    return c


def part2(data):
    """Solve part 2."""
    last_index = len(data) - 1
    c = 0
    # цикл по строкам
    for row in range(last_index):
        # цикл по колонкам от первой до предпоследней клеткм
        for col in range(last_index):

            # перебрать все dr и dc
            for dr in range(0, last_index - row + 1):
                for dc in range(1, last_index - col + 1):
                    if row + dr + dc > last_index or col + dc - dr < 0 or col - dr < 0:
                        continue
                    # если в всех углах деревья, то счёт += 1
                    if (data[row][col] == "#" and
                        data[row + dr][col + dc] == "#" and
                        data[row + dr + dc][col + dc - dr] == "#" and
                        data[row + dc][col - dr] == "#"):
                        c += 1

    return c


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
