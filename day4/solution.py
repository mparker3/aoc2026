from pathlib import Path


def part1(lines: list[str]):
    pass


def part2(lines: list[str]):
    pass


def _main():
    input_path = Path(__file__).with_name('input.txt')
    with open(input_path) as file:
        lines = [line.rstrip('\n') for line in file]

    print(f'Part 1: {part1(lines)}')
    print(f'Part 2: {part2(lines)}')


if __name__ == '__main__':
    _main()
