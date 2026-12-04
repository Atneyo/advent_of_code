from pathlib import Path

# find directory where solution.py is
SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_DIR / "input.txt"
SAMPLE_PATH = SCRIPT_DIR / "sample.txt"

# Day 4: Perilous Pier

def part1(input_data: str) -> int:
    barcodes = input_data.split("\n")
    
    result=0
    for barcode in barcodes:
        result+=len(find_smallest_pattern(barcode))
    
    return result

def find_smallest_pattern(barcode):
    n = len(barcode)

    if n==1:
        return ['?']
    
    for i in range(1,n+1):
        pattern = ['?']*i
        for j in range(n):
            if barcode[j] != '?':
                if pattern[j%i]=='?':
                    pattern[j%i]=barcode[j]
                elif pattern[j%i]!=barcode[j]:
                    break
            if j==n-1:
                return pattern
    
    return []

def part2(input_data: str) -> int:
    barcode = input_data.replace("\n","")
    return len(find_smallest_pattern(barcode))

if '__main__'==__name__:
    import sys
    sys.path.insert(0, str(SCRIPT_DIR.parents[1]))
    from utils import read_file

    print(f'Part 1 - sample: {part1(read_file(SAMPLE_PATH))}')
    print(f'Part 1 - input: {part1(read_file(INPUT_PATH))}')
    print(f'Part 2 - sample: {part2(read_file(SAMPLE_PATH))}')
    print(f'Part 2 - input: {part2(read_file(INPUT_PATH))}')