from pathlib import Path

# find directory where solution.py is
SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_DIR / "input.txt"
SAMPLE_PATH = SCRIPT_DIR / "sample.txt"

# Day 8: Word Pass 

def part1(input_data: str) -> int:
    input_data_split = input_data.split("\n")
    seed = input_data_split[0].split(" ")[-1]
    password_start = int(input_data_split[1].split(" ")[-1])
    password_length = int(input_data_split[2].split(" ")[-1])

    N = 1
    while len(seed)<password_start-1+password_length:
        part_to_add = seed[N-1:2*N-1]
        seed+=part_to_add[::-1]
        N+=1

    return seed[password_start-1:password_start-1+password_length]

def part2(input_data: str) -> int:
    return

if '__main__'==__name__:
    import sys
    sys.path.insert(0, str(SCRIPT_DIR.parents[1]))
    from utils import read_file

    print(f'Part 1 - sample: {part1(read_file(SAMPLE_PATH))}')
    print(f'Part 1 - input: {part1(read_file(INPUT_PATH))}')
    # print(f'Part 2 - sample: {part2(read_file(SAMPLE_PATH))}')
    # print(f'Part 2 - input: {part2(read_file(INPUT_PATH))}')