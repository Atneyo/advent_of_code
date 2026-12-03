from io import StringIO
from pathlib import Path

# find directory where solution.py is
SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_DIR / "input.txt"
SAMPLE_PATH = SCRIPT_DIR / "sample.txt"

# Day 1: Dusty Shed

def part1(input_data: str) -> int:

    occurrences = dict()

    with StringIO(input_data) as file:
        for line in file:
            id = line.strip()
            if occurrences.get(id):
                occurrences[id]+=1
            else:
                occurrences[id]=1
    
    maxs = [0]*3
    maxs_id = [0]*3
    for key, value in occurrences.items():
        for i in range(3):
            if value>maxs[i]:
                for j in range(len(maxs)-1,i,-1):
                    maxs[j]=maxs[j-1]
                    maxs_id[j]=maxs_id[j-1]
                maxs[i]=value
                maxs_id[i]=key
                break
                
    return int(maxs_id[0])*int(maxs_id[1])*int(maxs_id[2])

def part2(input_data: str) -> int:

    occurrences = dict()

    with StringIO(input_data) as file:
        for line in file:
            id = line.strip()
            if occurrences.get(id):
                occurrences[id]+=1
            else:
                occurrences[id]=1

    mins = [None]*3
    mins_id = [0]*3
    for key, value in occurrences.items():
        for i in range(3):
            if not mins[i] or value<mins[i]:
                for j in range(len(mins)-1,i,-1):
                    mins[j]=mins[j-1]
                    mins_id[j]=mins_id[j-1]
                mins[i]=value
                mins_id[i]=key
                break
    return int(mins_id[0])*int(mins_id[1])*int(mins_id[2])

if '__main__'==__name__:
    import sys
    sys.path.insert(0, str(SCRIPT_DIR.parents[1]))
    from utils import read_file

    print(f'Part 1 - sample: {part1(read_file(SAMPLE_PATH))}')
    print(f'Part 1 - input: {part1(read_file(INPUT_PATH))}')
    print(f'Part 2 - sample: {part2(read_file(SAMPLE_PATH))}')
    print(f'Part 2 - input: {part2(read_file(INPUT_PATH))}')