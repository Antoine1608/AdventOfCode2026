# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 10:10:21 2026

@author: John
"""

from collections import Counter
from functools import reduce
import sys

def parse_entry(entry):
    with open(entry) as f:
        input = f.read().split('\n')[:-1]
        return list(map(lambda x : int(x), input))
        
def part1(entry):
    input = parse_entry(entry)
    print('part 1 : ', reduce(lambda a, b : a*b,[x[0] for x in Counter(input).most_common(3)]))

def part2(entry):
    input = parse_entry(entry)
    print('part 2 : ', reduce(lambda a, b : a*b,[x[0] for x in Counter(input).most_common()[-3:]]))

if __name__ == "__main__":
    input = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    part1(input)
    part2(input)