from io import StringIO
from pathlib import Path

# find directory where solution.py is
SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_DIR / "input.txt"
SAMPLE_PATH = SCRIPT_DIR / "sample.txt"

# Day 2: Fulminating Farmland 

def part1(input_data: str) -> int:

    with StringIO(input_data) as file:
        for line in file:
            program = list(line.strip())

    result = 0

    dep_value = 0 # r:0
    positions = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    positions_length = len(positions.keys())
    for dest in program:
        dest_value = positions[dest]
        if dest_value > dep_value:
            result += dest_value-dep_value
            dep_value=dest_value
        else:
            result += (positions_length-dep_value) + dest_value
            dep_value=dest_value
    return result

def part1_v2(input_data: str) -> int:
    with StringIO(input_data) as file:
        for line in file:
            program = list(line.strip())

    result = 0

    dep_value = 1 # r:1
    positions = {'r':1, 'o':2, 'y':3, 'g':4, 'b':5, 'v':6}
    for dest in program:
        dest_value = positions[dest]
        current = (dest_value-dep_value)%6
        if current ==0:
            result+=6
        else:
            result+=current
        dep_value=dest_value
    return result

def part2(input_data: str) -> int:

    occurences = [0]*6
    positions = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

    with StringIO(input_data) as file:
        for line in file:
            for c in line.strip():
                occurences[positions[c]]+=1

    result=0
    dep_value = 0
    current_value = 0
    for i in range(dep_value, dep_value-len(positions), -1):
        imod6 = i%6
        o = occurences[imod6]
        if o>0:
            if imod6 == current_value:
                result+=o*6
            else:
                result+= (imod6 - current_value)%6 + (o-1)*6
            current_value=imod6

    return result

def part2_v2(input_data):
    with StringIO(input_data) as file:
            for line in file:
                return 6*len(line.strip())-5

if '__main__'==__name__:
    import sys
    sys.path.insert(0, str(SCRIPT_DIR.parents[1]))
    from utils import read_file

    print(f'Part 1 - sample: {part1(read_file(SAMPLE_PATH))}')
    print(f'Part 1 - input: {part1(read_file(INPUT_PATH))}')
    print(f'Part 2 - sample: {part2(read_file(SAMPLE_PATH))}')
    print(f'Part 2 - input: {part2(read_file(INPUT_PATH))}')