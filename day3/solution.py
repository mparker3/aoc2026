from itertools import combinations
from math import sqrt
from pathlib import Path

class Grid:
    def __init__(self, lines):
        self._grid = lines
        self.height = len(lines)
        self.width = len(lines[0])
        self.trees = []
        for j in range(self.height):
            for i in range(self.width):
                if self._grid[j][i] == '#':
                    self.trees.append((j, i))

    def is_tree(self, y, x):
        if y < 0 or x < 0:
            return False
        try:
            return self._grid[y][x] == '#'
        except IndexError:
            return False
    def check_square_at(self, y, x, side_len):
        # bounds check 
        if y + side_len >= self.height:
            return False
        return self.is_tree(y + side_len, x) and self.is_tree(y, x + side_len) and self.is_tree(y + side_len, x + side_len)

    def get_possible_side_lens_from_position(self, y, x):
        relative_side_lens = []
        for i in range(x+1, self.width):
            if self.is_tree(y, i):
                relative_side_lens.append(i-x)
        return relative_side_lens

    def get_possible_squares_at_position(self, y, x):
        squares = set()
        for (t_y, t_x) in self.trees:
            # pick one relationship:
            if y != t_y or x != t_x:
                d_y, d_x = t_y - y, t_x - x
                # take the difference between this tree and the other
                # and rotate it
                if self.is_tree(y - d_x, x + d_y) and self.is_tree(t_y - d_x, t_x + d_y):
                    squares.add(tuple(sorted([(y, x), (t_y, t_x), (y - d_x, x + d_y), (t_y - d_x, t_x + d_y)])))
        return squares




def part1(lines: list[str]):
    square_count = 0
    g = Grid(lines)
    for i in range(g.width):
        for j in range(g.height):
            if g.is_tree(j, i):
                lens = g.get_possible_side_lens_from_position(j, i)
                for l in lens:
                    if g.check_square_at(j, i, l):
                        square_count += 1
    return square_count

def part2(lines: list[str]):
    uniq_squares = set()
    g = Grid(lines)
    for (j, i) in g.trees:
        if g.is_tree(j, i):
            uniq_squares = uniq_squares | g.get_possible_squares_at_position(j, i)
    import pdb; pdb.set_trace()
    return len(uniq_squares)




def _main():
    input_path = Path(__file__).with_name('input.txt')
    with open(input_path) as file:
        lines = [line.rstrip('\n') for line in file]

    print(f'Part 1: {part1(lines)}')
    print(f'Part 2: {part2(lines)}')


if __name__ == '__main__':
    _main()
