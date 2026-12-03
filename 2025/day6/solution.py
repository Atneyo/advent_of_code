from io import StringIO
from pathlib import Path
import operator

# find directory where solution.py is
SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_DIR / "input.txt"
SAMPLE_PATH = SCRIPT_DIR / "sample.txt"

# Day 6: Trash Compactor

operators = {'+': operator.add, '*' : operator.mul}
neutral_value = {'+' : 0, '*' : 1}

def part1(input_data: str) -> int:

    result = 0
    problems = []
    with StringIO(input_data) as file:
        for line in file:
            problems.append(line.split())
    for i in range(len(problems[0])):
        sub_result = neutral_value[problems[-1][i]]
        for j in range(len(problems)-1):
            sub_result = operators[problems[-1][i]](sub_result, int(problems[j][i]))
        result+=sub_result
    return result

def part2(input_data: str) -> int:
    result=0
    problems = []
    
    with StringIO(input_data) as file:
        line_list = list(file)
        for line in line_list[:len(line_list)-1]:
            problems.append(list(line))
        op = line_list[-1].split()
    
    op_count = len(op)-1
    sub_result=neutral_value[op[op_count]]
    for i in range(len(problems[0])-1):
        number = ""
        for j in range(len(problems)):
            if problems[j][len(problems[0])-i-2]!=' ':
                number+=problems[j][len(problems[0])-i-2]
        
        if number=="":
            result+=sub_result
            op_count-=1
            sub_result = neutral_value[op[op_count]]
        else:
            sub_result = operators[op[op_count]](sub_result,int(number))

    return result+sub_result

if '__main__'==__name__:
    import sys
    sys.path.insert(0, str(SCRIPT_DIR.parents[1]))
    from utils import read_file

    print(f'Part 1 - sample: {part1(read_file(SAMPLE_PATH))}')
    print(f'Part 1 - input: {part1(read_file(INPUT_PATH))}')
    print(f'Part 2 - sample: {part2(read_file(SAMPLE_PATH))}')
    print(f'Part 2 - input: {part2(read_file(INPUT_PATH))}')