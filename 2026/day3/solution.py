from io import StringIO
from pathlib import Path

# find directory where solution.py is
SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_DIR / "input.txt"
SAMPLE_PATH = SCRIPT_DIR / "sample.txt"

# Day 3: Foggy Forest

def part1(input_data: str) -> int:

    forest = []

    with StringIO(input_data) as file:
        for line in file:
            forest.append(list(line.strip()))

    result = 0

    for l in range(len(forest)):
        line=forest[l]
        for i in range(len(line)):
            if line[i]=='#':
                for j in range(i+1,len(line)):
                    if line[j]=='#':
                        bottom_index = l+j-i
                        if bottom_index<len(forest) and forest[bottom_index][j]=='#' and forest[bottom_index][i]=='#':
                            result+=1
    
    return result

def part2(input_data: str) -> int:

    forest = []
    
    with StringIO(input_data) as file:
        for line in file:
            forest.append(list(line.strip()))

    result = 0

    for l in range(len(forest)):
        line=forest[l]
        for i in range(len(line)):
            if line[i]=='#':
                for j_line in range(l,len(forest)):
                    for j in range(len(line)):
                        if j<=i and j_line==l:
                            continue
                        if forest[j_line][j]=='#':
                            delta_x = j-i
                            delta_y = j_line-l
                            # a=[i,l]
                            # b=[j,j_line]
                            n = len(line)
                            m=len(forest)
                            c1=[i-delta_y,l+delta_x]
                            c2=[i+delta_y,l-delta_x]
                            d1=[j-delta_y,j_line+delta_x]
                            d2=[j+delta_y,j_line-delta_x]
                            if c1[0]<n and c1[0]>=0 and c1[1]<m and c1[1]>=0 and forest[c1[1]][c1[0]]=='#' and d1[0]<n and d1[0]>=0 and d1[1]<m and d1[1]>=0 and forest[d1[1]][d1[0]]=='#':
                                result+=1
                            if c2[0]<n and c2[0]>=0 and c2[1]<m and c2[1]>=0 and forest[c2[1]][c2[0]]=='#' and d2[0]<n and d2[0]>=0 and d2[1]<m and d2[1]>=0 and forest[d2[1]][d2[0]]=='#':
                                result+=1
    
    return result//4

def part2_v2(input_data: str) -> int:

    trees = []
    forest = []

    line_index = 0
    with StringIO(input_data) as file:
        for line in file:
            forest.append(list(line.strip()))
            for i in range(len(line.strip())):
                trees.append([i,line_index])
            line_index+=1

    result=0
    for i in range(len(trees)):
        for j in range(i+1,len(trees)):
            a=trees[i]
            b=trees[j]
            delta_x = b[0]-a[0]
            delta_y = b[1]-a[1]
            n = len(forest[0])
            m = len(forest)
            c1=[a[0]-delta_y,a[1]+delta_x]
            c2=[a[0]+delta_y,a[1]-delta_x]
            d1=[b[0]-delta_y,b[1]+delta_x]
            d2=[b[0]+delta_y,b[1]-delta_x]

            if c1[0]<n and c1[0]>=0 and c1[1]<m and c1[1]>=0 and forest[c1[1]][c1[0]]=='#' and d1[0]<n and d1[0]>=0 and d1[1]<m and d1[1]>=0 and forest[d1[1]][d1[0]]=='#':
                result+=1
            if c2[0]<n and c2[0]>=0 and c2[1]<m and c2[1]>=0 and forest[c2[1]][c2[0]]=='#' and d2[0]<n and d2[0]>=0 and d2[1]<m and d2[1]>=0 and forest[d2[1]][d2[0]]=='#':
                result+=1

    return result//4

if '__main__'==__name__:
    import sys
    sys.path.insert(0, str(SCRIPT_DIR.parents[1]))
    from utils import read_file

    print(f'Part 1 - sample: {part1(read_file(SAMPLE_PATH))}')
    print(f'Part 1 - input: {part1(read_file(INPUT_PATH))}')
    print(f'Part 2 - sample: {part2(read_file(SAMPLE_PATH))}')
    print(f'Part 2 - input: {part2(read_file(INPUT_PATH))}')