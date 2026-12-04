import argparse
from pathlib import Path


def part1(lines: list[str]):
    pass


def part2(lines: list[str]):
    pass


def _main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '-s', '--sample',
        action='store_true',
        help='Run against sample.txt instead of input.txt',
    )
    args = parser.parse_args()

    input_name = 'sample.txt' if args.sample else 'input.txt'
    input_path = Path(__file__).with_name(input_name)
    with open(input_path) as file:
        lines = [line.rstrip('\n') for line in file]

    print(f'Part 1: {part1(lines)}')
    print(f'Part 2: {part2(lines)}')


if __name__ == '__main__':
    _main()
