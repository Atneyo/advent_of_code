from pathlib import Path
import numpy as np

# find directory where solution.py is
SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_PATH = SCRIPT_DIR / "input.txt"
SAMPLE_PATH = SCRIPT_DIR / "sample.txt"

# Day 6: Obscured Airfield

def part1(input_data: str) -> int:
    leds = dict()
    max_led = 0
    for line in input_data.split("\n"):
        line_split = line.split("-")
        current_led = line_split[0]
        if int(current_led) > max_led:
            max_led = int(current_led)
        neighbors_leds = line_split[1].split(",")
        for neighbor in neighbors_leds:
            if leds.get(current_led):
                leds[current_led].append(neighbor)
            else:
                leds[current_led]=[neighbor]
            if leds.get(neighbor):
                leds[neighbor].append(current_led)
            else:
                leds[neighbor]=[current_led]
    corner_leds = []
    for key,value in leds.items():
        if len(value)==2:
            corner_leds.append(key)
            if len(corner_leds)==4:
                break
    corner_distances = []
    for c in corner_leds:
        corner_distances.append(breadth_first_search(c,leds, max_led))
    for i in range(1,len(leds)):
        if corner_distances[0][i]==corner_distances[1][i] and corner_distances[1][i]==corner_distances[2][i] and corner_distances[2][i]==corner_distances[3][i]:
            return i
    return 0

def breadth_first_search(led,leds, max_led):
    distances_led = [-1]*(max_led+1)
    distance = 0
    neighbors = [led]
    seen = [led]
    while len(neighbors)!=0:
        last_neighbors = neighbors
        neighbors = []
        for l in last_neighbors:
            distances_led[int(l)]=distance
            for neighbor in leds[l]:
                if not neighbor in seen:
                    neighbors.append(neighbor)
                    seen.append(neighbor)
        distance+=1
    return distances_led

def part2(input_data: str) -> int:
    leds_to_find = [['2026',0,0], ['1',0,0], ['2',0,0], ['3',0,0]] # [goal, led1, led2, led3]

    leds = dict()
    for line in input_data.split("\n"):
        line_split = line.split("-")
        current_led = line_split[0]
        neighbors_leds = line_split[1].split(",")
        for neighbor in neighbors_leds:
            if leds.get(current_led):
                leds[current_led].append(neighbor)
            else:
                leds[current_led]=[neighbor]
            if leds.get(neighbor):
                leds[neighbor].append(current_led)
            else:
                leds[neighbor]=[current_led]
    # find a corner
    corner_led = 0
    for key,value in leds.items():
        if len(value)==2:
            corner_led=key
            break
    added_leds = [corner_led,leds[corner_led][0],leds[corner_led][1]]
    lighting_system = [[corner_led]]
    lighting_system[0].append(leds[corner_led][0])
    lighting_system.append([leds[corner_led][1]])
    leds_to_find = update_values_to_find(leds_to_find,[corner_led,0,0])
    leds_to_find = update_values_to_find(leds_to_find,[leds[corner_led][0],0,1])
    leds_to_find = update_values_to_find(leds_to_find,[leds[corner_led][1],1,0])
    # find first line
    break_condition = False
    while not break_condition:
        current_led = lighting_system[0][-1]
        for l in leds[current_led]:
            if len(leds[l])==3 and not l in added_leds:
                lighting_system[0].append(l)
                leds_to_find = update_values_to_find(leds_to_find,[l,0,len(lighting_system[0])-1])
                added_leds.append(l)
                break
            if len(leds[l])==2 and not l in added_leds:
                lighting_system[0].append(l)
                leds_to_find = update_values_to_find(leds_to_find,[l,0,len(lighting_system[0])-1])
                break_condition=True
                added_leds.append(l)
                break
    # find first column
    break_condition = False
    while not break_condition:
        current_led = lighting_system[-1][0]
        for l in leds[current_led]:
            if len(leds[l])==3 and not l in added_leds:
                lighting_system.append([l])
                leds_to_find = update_values_to_find(leds_to_find,[l,len(lighting_system)-1,0])
                added_leds.append(l)
                break
            if len(leds[l])==2 and not l in added_leds:
                lighting_system.append([l])
                leds_to_find = update_values_to_find(leds_to_find,[l,len(lighting_system)-1,0])
                break_condition=True
                added_leds.append(l)
                break
    # complete lighting system line per line
    m_column = len(lighting_system[0])
    n_line = len(lighting_system)
    for i in range(1,n_line):
        for j in range(1,m_column):
            led_above = lighting_system[i-1][j]
            for l in leds[lighting_system[i][j-1]]:
                if l not in added_leds and l in leds[led_above]:
                    lighting_system[i].append(l)
                    leds_to_find = update_values_to_find(leds_to_find,[l,i,j])
                    added_leds.append(l)
    return find_led(leds_to_find,[[47,30],[29,59],[56,35]])

def update_values_to_find(values_to_find,value):
    for i in range(len(values_to_find)):
        if values_to_find[i][0]==value[0]:
            values_to_find[i][1]=value[1]
            values_to_find[i][2]=value[2]
            break
    return values_to_find

def find_led(leds_to_find, leds_base):
    # leds_to_find = [led to find', a', b', c']
    # leds_base = [a, b, c]
    P1 = np.array([leds_to_find[1][1],leds_to_find[1][2]])
    P2 = np.array([leds_to_find[2][1],leds_to_find[2][2]])
    P3 = np.array([leds_to_find[3][1],leds_to_find[3][2]])
    
    Q1 = np.array([leds_base[0][0],leds_base[0][1]])
    Q2 = np.array([leds_base[1][0],leds_base[1][1]])
    Q3 = np.array([leds_base[2][0],leds_base[2][1]])
    
    P_led = np.array([leds_to_find[0][1],leds_to_find[0][2]])
    
    M1 = np.array([[1,0],[0,1]])
    M2 = np.array([[0,-1],[1,0]])
    M3 = np.array([[-1,0],[0,-1]])
    M4 = np.array([[0,1],[-1,0]])
    M5 = np.array([[1,0],[0,-1]])
    M6 = np.array([[-1,0],[0,1]])
    M7 = np.array([[0,1],[1,0]])
    M8 = np.array([[0,-1],[-1,0]])
    
    M = [M1,M2,M3,M4,M5,M6,M7,M8]
    for m in M:
        T = Q1 - m@P1
        if np.array_equal(Q2, m@P2+T) and np.array_equal(Q3, m@P3+T):
            return m@P_led+T
    return

if '__main__'==__name__:
    import sys
    sys.path.insert(0, str(SCRIPT_DIR.parents[1]))
    from utils import read_file

    print(f'Part 1 - sample: {part1(read_file(SAMPLE_PATH))}')
    print(f'Part 1 - input: {part1(read_file(INPUT_PATH))}')
    # need modifications for sample (led to find = 7 and a,b,c coordinates)
    # print(f'Part 2 - sample: {part2(read_file(SAMPLE_PATH))}')
    print(f'Part 2 - input: {part2(read_file(INPUT_PATH))}')