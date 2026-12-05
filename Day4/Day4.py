from itertools import cycle
import sys

def parse_entry(entry):
    with open(entry) as f:
        input = f.read().splitlines()
    return input

def codeur(line):
    code = list('x')
    n = 1
    ok = False
    while ok == False:    
        for i, d in enumerate(line):
            ok = True
            if d == '?':
                continue
            if d == code[i%len(code)]:
                continue
            elif code[i%len(code)] == 'x':
                code[i%len(code)] = d
                continue
            else:
                ok = False
                n +=1
                code = n*list('x')
                break       
    return len(code)
    
def part1(entry):
    input = parse_entry(entry)
    count = 0
    for i in range(len(input)):
        count += codeur(input[i])
    print("Part 1 : ", count)

def part2(entry):
    input = parse_entry(entry)
    new_input = ''.join(input)
    print("Part 2 : ", codeur(new_input))

if __name__ == "__main__":
    entry = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    part1(entry)
    part2(entry)