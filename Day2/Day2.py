from itertools import cycle
import sys

def parse_entry(entry):
    with open(entry) as f:
        return f.read().strip()

def part1(entry):
    input = parse_entry(entry)

    if input.startswith('r'):
        d = 5
    else:
        d = -1
    chaine = iter(cycle('roygbv'))
    for i in input :
        while i != next(chaine):
            d += 1
        d += 1      
    print('part 1 : ', d)

def part2(entry):
    input = parse_entry(entry)
    ordre = dict(zip('rvbgyo', range(6)))
    arrangement = ''.join(sorted(input, key=ordre.get))

    if arrangement.startswith('r'):
            d = 5
    else:
        d = -1
    chaine = iter(cycle('roygbv'))
    for i in arrangement :
        while i != next(chaine):
            d += 1
        d += 1      
    print('part 2 : ', d)

if __name__ == "__main__":
    entry = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    part1(entry)
    part2(entry)