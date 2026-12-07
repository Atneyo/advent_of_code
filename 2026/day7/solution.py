from pathlib import Path

# find directory where solution.py is
SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_DIR / "input.txt"
SAMPLE_PATH = SCRIPT_DIR / "sample.txt"

# Day 7: Lava Flows 

def part1(input_data: str) -> int:
    instructions = dict()
    for line in input_data.split("\n"):
        line_split = line.split(" ",1)
        instructions[line_split[0]]=line_split[1]
    return evaluate("SHOVEL",instructions)

def evaluate(location: str, instructions: dict) -> list:
    current_instruction = instructions[location]
    if "at" in current_instruction:
        coordinates = current_instruction.split(" ")[-1].split(",")
        return [int(coordinates[0]),int(coordinates[1])]
    elif "from" in current_instruction:
        instruction_split = current_instruction.split(" ")
        coordinates_from = evaluate(instruction_split[-1],instructions)
        deltas = instruction_split[1].split(",")
        delta_x = int(deltas[0][1:])
        delta_y = int(deltas[1][1:])
        if deltas[0][0]=="-":
            delta_x = -delta_x
        if deltas[1][0]=="-":
            delta_y = -delta_y
        return [coordinates_from[0]+delta_x,coordinates_from[1]+delta_y]
    else: # between in current_instruction
        instruction_split = current_instruction.split(" ")
        first_coordinates = evaluate(instruction_split[2],instructions)
        second_coordinates = evaluate(instruction_split[4],instructions)
        x = (first_coordinates[0]+second_coordinates[0])//2
        y = (first_coordinates[1]+second_coordinates[1])//2
        return [x,y]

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