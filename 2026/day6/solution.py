from pathlib import Path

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

    return

if '__main__'==__name__:
    import sys
    sys.path.insert(0, str(SCRIPT_DIR.parents[1]))
    from utils import read_file

    print(f'Part 1 - sample: {part1(read_file(SAMPLE_PATH))}')
    print(f'Part 1 - input: {part1(read_file(INPUT_PATH))}')
    # print(f'Part 2 - sample: {part1(read_file(SAMPLE_PATH))}')
    # print(f'Part 2 - input: {part1(read_file(INPUT_PATH))}')