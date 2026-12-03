from io import StringIO
from pathlib import Path

# find directory where solution.py is
SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_DIR / "input.txt"
SAMPLE_PATH = SCRIPT_DIR / "sample.txt"

# Day 1: Secret Entrance

def part1(input_data: str) -> int:
    file = StringIO(input_data)

    dial_position = 50
    result = 0

    for line in file:
        direction = line[0]
        rotation = line[1:].strip()
        if direction == "R":
            dial_position = (dial_position + int(rotation)) % 100
        else:
            dial_position = abs((dial_position - int(rotation)) % 100)
        if dial_position == 0:
            result += 1

    file.close()

    return result

def part2(input_data: str) -> int:
    file = StringIO(input_data)
    
    dial_position = 50
    result = 0
    
    for line in file:
        direction = line[0]
        rotation = line[1:].strip()
        if direction == "R":
            result += (dial_position + int(rotation)) // 100
            dial_position = (dial_position + int(rotation)) % 100
            
        else:
            r = int(rotation)
            if dial_position-r<=0:
                # 0 passed at least once
                result+= 1+ (r-dial_position)//100
            if dial_position==0:
                result-=1
            dial_position = (dial_position - int(rotation)) % 100

    file.close()

    return result

if '__main__'==__name__:
    import sys
    sys.path.insert(0, str(SCRIPT_DIR.parents[1]))
    from utils import read_file

    print(f'Part 1 - sample: {part1(read_file(SAMPLE_PATH))}')
    print(f'Part 1 - input: {part1(read_file(INPUT_PATH))}')
    print(f'Part 2 - sample: {part2(read_file(SAMPLE_PATH))}')
    print(f'Part 2 - input: {part2(read_file(INPUT_PATH))}')