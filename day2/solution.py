from pathlib import Path
from collections import Counter

def part1(lines: list[str]):
    total_distance = 0
    for char in lines[0]:
        traveled = traverse(total_distance, char)
        total_distance += traveled
    return total_distance

def traverse(current_position, target):
    current_pos = current_position % 6
    current_char = 'roygbv'[current_pos]
    start = 'roygbvroygbv'.find(current_char)
    end = 'roygbvroygbv'.find(target, start + 1)
    return end - start

def part2(lines: list[str]):
    total_distance = 0
    for char in optimal_rearrange(lines[0]):
        traveled = traverse(total_distance, char)
        total_distance += traveled
    return total_distance

def optimal_rearrange(input):
    current = 'r'
    rearranged = ''
    c = Counter(input)
    # greedily find most valuable input
    # this could probaably be a nested list comp
    most_valuable_from = {
        'r': ['r', 'v', 'b', 'g', 'y', 'o'], 
        'o': ['o', 'r', 'v', 'b', 'g', 'y'], 
        'y': ['y', 'o', 'r', 'v', 'b', 'g'],
        'g': ['g', 'y', 'o', 'r', 'v', 'b'],
        'b': ['b', 'g', 'y', 'o', 'r', 'v'],
        'v': ['v', 'b', 'g', 'y', 'o', 'r'],
    }
    for _ in range(len(input)):
        most_val_at_pos = most_valuable_from[current]
        for char in most_val_at_pos:
            if c[char] > 0:
                c.subtract(Counter(char))
                current = char
                rearranged += char
                break
    return rearranged

def _main():
    input_path = Path(__file__).with_name('input.txt')
    with open(input_path) as file:
        lines = [line.rstrip('\n') for line in file]

    print(f'Part 1: {part1(lines)}')
    print(f'Part 2: {part2(lines)}')


if __name__ == '__main__':
    _main()
