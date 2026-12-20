# aoc_template.py
import pathlib
import sys
from itertools import count


def parse(puzzle_input):
    """Parse input."""
    # Здесь нужно реализовать логику разбора
    return puzzle_input.strip().splitlines()


def fit(template, barcode):
    """Fix barcode."""
    tmpl = template * 8
    for i in range(len(barcode)):
        if barcode[i] != tmpl[i] and barcode[i] != "?":
            return False
    return True

def count_instructions(barcode):
    for a in ["r", "o", "y", "g", "b", "v"]:
        if fit(f"{a}", barcode):
            return 1

    for a in ["r", "o", "y", "g", "b", "v"]:
        for b in ["r", "o", "y", "g", "b", "v"]:
            if fit(f"{a}{b}", barcode):
                return 2

    for a in ["r", "o", "y", "g", "b", "v"]:
        for b in ["r", "o", "y", "g", "b", "v"]:
            for c in ["r", "o", "y", "g", "b", "v"]:
                if fit(f"{a}{b}{c}", barcode):
                    return 3

    for a in ["r", "o", "y", "g", "b", "v"]:
        for b in ["r", "o", "y", "g", "b", "v"]:
            for c in ["r", "o", "y", "g", "b", "v"]:
                for d in ["r", "o", "y", "g", "b", "v"]:
                    if fit(f"{a}{b}{c}{d}", barcode):
                        return 4

    for a in ["r", "o", "y", "g", "b", "v"]:
        for b in ["r", "o", "y", "g", "b", "v"]:
            for c in ["r", "o", "y", "g", "b", "v"]:
                for d in ["r", "o", "y", "g", "b", "v"]:
                    for e in ["r", "o", "y", "g", "b", "v"]:
                        if fit(f"{a}{b}{c}{d}{e}", barcode):
                            return 5

    for a in ["r", "o", "y", "g", "b", "v"]:
        for b in ["r", "o", "y", "g", "b", "v"]:
            for c in ["r", "o", "y", "g", "b", "v"]:
                for d in ["r", "o", "y", "g", "b", "v"]:
                    for e in ["r", "o", "y", "g", "b", "v"]:
                        for f in ["r", "o", "y", "g", "b", "v"]:
                            if fit(f"{a}{b}{c}{d}{e}{f}", barcode):
                                return 6

    for a in ["r", "o", "y", "g", "b", "v"]:
        for b in ["r", "o", "y", "g", "b", "v"]:
            for c in ["r", "o", "y", "g", "b", "v"]:
                for d in ["r", "o", "y", "g", "b", "v"]:
                    for e in ["r", "o", "y", "g", "b", "v"]:
                        for f in ["r", "o", "y", "g", "b", "v"]:
                            for g in ["r", "o", "y", "g", "b", "v"]:
                                if fit(f"{a}{b}{c}{d}{e}{f}{g}", barcode):
                                    return 7

    return 8


def part1(data):
    """Solve part 1."""

    c = 0
    # цикл по строкам
    for barcode in data:
        c += count_instructions(barcode)

    return c


def match(barcode: str, length: int):
    # разрезать строку на массив строк такой длины
    grid = [barcode[i:i + length] for i in range(0, len(barcode), length)]
    buffer = grid[0]
    for line in grid[1:]:
        for i in range(0, len(line)):
            # ? b ? b y
            # b ? ? b b
            if line[i] != "?" and buffer[i] != "?" and line[i] != buffer[i]:
                return False
            if buffer[i] == "?" and line[i] != "?":
                buffer = buffer[:i] + line[i] + buffer[i + 1:]

    return True


def part2(data):
    """Solve part 2."""

    barcode = ''.join(data)
    # цикл по длинам строк 5-5000
    for length in range(5, 5000):

        if match(barcode, length):
            return length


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
