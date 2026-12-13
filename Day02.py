# aoc_template.py
import pathlib
import sys


def parse(puzzle_input):
    """Parse input."""
    # Здесь нужно реализовать логику разбора
    return puzzle_input.strip().splitlines()


def part1(data):
    """Solve part 1."""
    pattern = "roygbv"
    #program = data[0]
    for line in data:
        program = line
        waypoints = pattern * (len(program) + 1)
        p = 0
        for i in program:

            while True:
                p += 1
                wp = waypoints[p]

                if wp == i:
                    break
        print(p)

    return p


def part2(data):
    """Solve part 2."""
    pattern = "roygbv"
    #program = data[0]
    for line in data:
        "r" * line.count("r")
        program = ("r" * line.count("r")
                 + "v" * line.count("v")
                 + "b" * line.count("b")
                 + "g" * line.count("g")
                 + "y" * line.count("y")
                 + "o" * line.count("o"))
        waypoints = pattern * (len(program) + 1)
        p = 0
        for i in program:

            while True:
                p += 1
                wp = waypoints[p]

                if wp == i:
                    break
        print(p)

    return p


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
