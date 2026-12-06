# aoc_template.py
import pathlib
import sys

def parse(puzzle_input):
    """Parse input."""
    # Здесь нужно реализовать логику разбора
    return puzzle_input.strip().splitlines()

def part1(data):
    """Solve part 1."""
    # создать второй массив
    count_list = []

    # пройти по 1 массиву
    for id in data:
        # взять из 1 массива значение и поискать во 2 массиве
        if int(id) not in [t[0] for t in count_list]:
            # если не нашли то добавить новый элемент во 2 массив
            t = int(id), data.count(id)
            count_list.append(t)

    print(count_list)

    #сортировать 2 массив от большего к меньшему
    count_list.sort(key=lambda x: x[1], reverse=True)
    print(count_list)
    #взять первые 3 значения
    return count_list[0][0] * count_list[1][0] * count_list[2][0]
    #перемножить и записать в ответ

def part2(data):
    """Solve part 2."""
    # создать второй массив
    count_list = []

    # пройти по 1 массиву
    for id in data:
        # взять из 1 массива значение и поискать во 2 массиве
        if int(id) not in [t[0] for t in count_list]:
            # если не нашли то добавить новый элемент во 2 массив
            t = int(id), data.count(id)
            count_list.append(t)

    print(count_list)

    #сортировать 2 массив от большего к меньшему
    count_list.sort(key=lambda x: x[1])
    print(count_list)
    #взять первые 3 значения
    return count_list[0][0] * count_list[1][0] * count_list[2][0]
    #перемножить и записать в ответ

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
