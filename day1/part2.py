from collections import Counter
from math import prod

def _main():
    ints = []
    with open('./input.txt') as file:
        for line in file:
            ints.append(int(line))
    c = Counter(ints)
    vals = [x for (x, _) in c.most_common()][::-1][:3]
    print(prod(vals))



if __name__ == '__main__': 
    _main()
