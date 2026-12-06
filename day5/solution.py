import argparse
import re
from pathlib import Path


def press_button(current_val, btn):
    clean = btn.strip('[').strip(']')
    if match := re.match(r'(\d+)->(\d+)', clean):
        return rep(current_val, int(match.group(1)), int(match.group(2)))
    elif match := re.match(r'(\d+)', clean):
        return add_digit(current_val, int(match.group(0)))
    elif match := re.match(r'\*(\d+)', clean):
        return mult(current_val, int(match.group(1)))
    elif match := re.match(r'\/(\d+)', clean):
        return div(current_val, int(match.group(1)))
    # explicit order here, this will match for above rules
    elif match := re.match(r'(\d+)', clean):
        return add_digit(current_val, int(match.group(0)))
    elif clean == 'oct':
        return to_oct(current_val)
    elif clean == 'bksp':
        return bksp(current_val)
    else:
        assert False

def safe_press_button(current_val, btn):
    curr = current_val
    clean = btn.strip('[').strip(']')
    if match := re.match(r'(\d+)->(\d+)', clean):
        new = rep(current_val, int(match.group(1)), int(match.group(2)))
    elif match := re.match(r'(\d+)', clean):
        new = add_digit(current_val, int(match.group(0)))
    elif match := re.match(r'\*(\d+)', clean):
        new = mult(current_val, int(match.group(1)))
    elif match := re.match(r'\/(\d+)', clean):
        new = div(current_val, int(match.group(1)))
    # explicit order here, this will match for above rules
    elif match := re.match(r'(\d+)', clean):
        new = add_digit(current_val, int(match.group(0)))
    elif clean == 'oct':
        new = to_oct(current_val)
    elif clean == 'bksp':
        new = bksp(current_val)
    else:
        assert False
    if len(str(new)) >= 5:
        return curr, True
    else:
        return new, False

def add_digit(curr, digit):
    if curr == 0:
        return int(digit)
    return int(str(curr) + str(digit))

def mult(curr, val):
    return curr * val

def div(curr, val):
    return curr // val

def rep(curr, old, new):
    return int(str(curr).replace(str(old), str(new)))

def to_oct(val):
    return int(oct(val)[2:])

def bksp(val):
    if len(str(val)) == 1:
        return 0
    return int(str(val)[:-1])

def part1(lines):
    buttons = lines[0].split()
    uniq = set()
    to_visit = [(0, 3, '0')]
    while len(to_visit) > 0: 
        (visiting, depth, chain) = to_visit.pop(0)
        # TODO(mparker) use this to term early
        uniq.add((visiting, chain))
        if depth == 0:
            continue
        for button in buttons:
            new_v = press_button(visiting, button)
            to_visit.append((new_v, depth - 1, chain + "(" + button + "," + str(new_v) + ") "))
    return sum(set([k for (k, v) in uniq]))

def part2(lines):
    buttons = lines[0].split()
    uniq = set()
    to_visit = [(0)]
    while len(to_visit) > 0: 
        visiting= to_visit.pop(0)
        uniq.add(visiting)
        # enqueue all unseen #s
        for button in buttons:
            new_v, term = safe_press_button(visiting, button)
            if not term and new_v not in uniq:
                to_visit.append(new_v)
    return sum(uniq)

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
