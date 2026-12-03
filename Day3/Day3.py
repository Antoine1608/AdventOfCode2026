from itertools import product, combinations
import numpy as np
import sys

def parse_entry(entry):
    with open(entry) as f:
        input = f.read().splitlines()
    lod = []
    for line, col in product(range(len(input)), range(len(input[0]))):
        if input[line][col] == "#":
            lod.append((line, col))
    return lod

def part1(entry):
    lod = parse_entry(entry)

    los = []
    for i in range(len(input)):
        for d in combinations([x for x in lod if x[0] == i], 2):
            l = d[1][1] - d[0][1]
            a = (d[0][0] + l, d[0][1])
            b = (d[0][0] + l, d[0][1]+l)
            if a in lod and b in lod:
                los.append((d[0], d[1], a, b))

    set(los)
    print(f"Part 1: {len(set(los))}")

def part2(entry):
    lod = parse_entry(entry)    
    los = set()
    for d in combinations(lod, 2):
        A = d[0]
        B = d[1]
        lx, ly = map(int, np.abs(np.array(A) - np.array(B)))
        C = ((A[0] + ly), (A[1] + lx))
        D = ((B[0] + ly), (B[1] + lx))
        AD = np.array(D) - np.array(A)
        BC = np.array(C) - np.array(B)
        diff = np.sqrt(AD[0]**2 + AD[1]**2) - np.sqrt(BC[0]**2 + BC[1]**2)

        if (C in lod) and (D in lod) and np.isclose(diff, 0):
            los.add(frozenset([A, B, C, D]))

    print(f"Part 2: {len(los)}")

if __name__ == "__main__":
    input = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    part1(input)
    part2(input)