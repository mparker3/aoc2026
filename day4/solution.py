import argparse
from collections import defaultdict
from pathlib import Path

ALPHABET = 'roygbv' 

def part1(lines: list[str]):
    min_cnt = 0
    # find minimal sequence
    for line in lines: 
        min_cnt += find_minimal_matching_subseq_len(line)
    return min_cnt

def find_minimal_matching_subseq_len(label):
    # try splitting at each position
    for llen in range(1, len(label)+1):
        splits = [label[i:i + llen] for i in range(0, len(label), llen)]
        max_split_len = max([len(split) for split in splits])
        pattern = '?' * max_split_len
        valid = True
        for split in splits:
            for idx in range(len(split)):
                if pattern[idx] == '?' or pattern[idx] == split[idx]:
                    pattern = pattern[:idx] + split[idx] + pattern[idx + 1:]
                elif split[idx] == '?':
                    pass
                else:
                    valid = False
        if valid:
            return max_split_len
    raise Exception("not possible")

def part2(lines: list[str]):
    return find_minimal_matching_subseq_len(''.join(lines))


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
