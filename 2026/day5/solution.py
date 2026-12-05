from pathlib import Path
import math

# find directory where solution.py is
SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_DIR / "input.txt"
SAMPLE_PATH = SCRIPT_DIR / "sample.txt"

# Day 5: Rhythmic Factory

def part1(input_data: str) -> int:
    buttons = [button[1:-1] for button in input_data.split(" ")]
    numbers = {0:True}
    for i in range(len(buttons)):
        # 1 button
        one_button = apply_button(buttons[i],0)
        if not numbers.get(one_button):
            numbers[one_button]=True
        for j in range(len(buttons)):
            # 2 buttons
            two_buttons = apply_button(buttons[i],0)
            two_buttons = apply_button(buttons[j],two_buttons)
            if not numbers.get(two_buttons):
                numbers[two_buttons]=True
            for k in range(len(buttons)):
                # 3 buttons
                three_buttons = apply_button(buttons[i],0)
                three_buttons = apply_button(buttons[j],three_buttons)
                three_buttons = apply_button(buttons[k],three_buttons)
                if not numbers.get(three_buttons):
                    numbers[three_buttons]=True
    result = 0
    for key in numbers.keys():
        result += key
    
    return result

def apply_button(button: str, number: int):
    if button == "oct":
        octal_str = oct(number)
        return int(octal_str[2:])
    elif button == "bksp":
        number_str = str(number)
        n = len(number_str)
        if n==1:
            return 0
        else:
            return int(number_str[0:n-1])
    elif button[0]=='/':
        button_value = int(button[1:])
        return math.floor(number/button_value)
    elif button[0]=='*':
        button_value = int(button[1:])
        return number*button_value
    elif '->' in button:
        button_values = button.split("->")
        value_to_replace = button_values[0]
        new_value = button_values[1]
        number_str = str(number)
        number_str=number_str.replace(value_to_replace,new_value)
        return int(number_str)
    else:
        number_str = str(number)
        number_str+=button
        return int(number_str)

def part2(input_data: str) -> int:
    buttons = [button[1:-1] for button in input_data.split(" ")]
    numbers = {0:True}
    new_values = [0]
    values=[]
    while(len(new_values)!=0):
        values = new_values
        new_values=[]
        for value in values:
            for button in buttons:
                new_value = apply_button_part_2(button,value)
                if not numbers.get(new_value):
                    numbers[new_value]=True
                    new_values.append(new_value)
    result = 0
    for key in numbers.keys():
        result+=key
    return result

def apply_button_part_2(button: str, number: int):
    if button == "oct":
        octal_str = oct(number)
        result = int(octal_str[2:])
    elif button == "bksp":
        number_str = str(number)
        n = len(number_str)
        if n==1:
            result= 0
        else:
            result= int(number_str[0:n-1])
    elif button[0]=='/':
        button_value = int(button[1:])
        result= math.floor(number/button_value)
    elif button[0]=='*':
        button_value = int(button[1:])
        result= number*button_value
    elif '->' in button:
        button_values = button.split("->")
        value_to_replace = button_values[0]
        new_value = button_values[1]
        number_str = str(number)
        number_str=number_str.replace(value_to_replace,new_value)
        result= int(number_str)
    else:
        number_str = str(number)
        number_str+=button
        result= int(number_str)
    if result<=9999:
        return result
    else:
        return number

if '__main__'==__name__:
    import sys
    sys.path.insert(0, str(SCRIPT_DIR.parents[1]))
    from utils import read_file

    print(f'Part 1 - sample: {part1(read_file(SAMPLE_PATH))}')
    print(f'Part 1 - input: {part1(read_file(INPUT_PATH))}')
    print(f'Part 2 - sample: {part2(read_file(SAMPLE_PATH))}')
    print(f'Part 2 - input: {part2(read_file(INPUT_PATH))}')