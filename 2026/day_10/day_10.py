"""
For each robot, find the shortest path that gets to its shelter.
The robot can travel to spaces that are '.' or 'S', not '#'.
To find the shortest path, we can use BFS (reminiscent of day 6).
Assume robots start on row 1

Algorithm:

`get_starting_coordinates`
Input: `map`
Output: set of tuples of ints
Steps:
- Get row at index 1
- Find all occurrences of @
- Return a set with (1, y) for each @

`get_valid_next_steps`
Input: map, coordinates
Output: set of tuples of ints
Steps:
- Create empty set `possible_next_steps`
- Get coordinates for up, down, left, right
- For each coordinate pair for up, down, left, right:
    - If symbol at that coordinate pair is '.' or 'S', add to `possible_next_steps`
- Return `possible_next_steps`

`get_shortest_path_length`
Input: map, start coordinates, end coordinates
Output: int
Algorithm:
    - If map symbol at start coordinates matches shelter symbol, return 0
    - Initialize an set `next`, include the start coordinates
    - Initialize an set `seen`, include the start coordinates
    - Initialize a `count` to 0
    - Initialize `found_shelter` to False
    - Until we reach a break condition:
        - Initialize empty set `connected`
        - For each coordinate in `next`:
            - If symbol on map at those coordinates is 'S', set `found_shelter` to True and break
            - Get the coordinates that the start coordinate can travel to from the map (`get_valid_next_steps`) -> add to `connected`
        - If `found_shelter` is True:
            break
        - Increment count by 1
        - Reassign `next` to a new set of coordinates in `connected` that are not in `seen`
        - Add all `connected` coordinates to `seen`
    - Return `count`


`get_total_steps`
Input: map
Output: int
Steps
- Get the starting coordinates (row_idx, col_idx) for each robot
- Initialize a count `steps` 0
- For each robot starting coordinate:
    - Use BFS to traverse until we reach 'S'
    - Increment `steps` by the number of steps it took
- Return `steps`


Main:
- Initialize `product` to 1
- For each map:
    - Get step count -> `get_total_steps`
    - Multiply product by step count
- Return product

"""

all_maps = []

with open('day_10.txt', 'r') as file:
    current_map = []
    for line in file:
        if line == '\n':
            all_maps.append(current_map)
            current_map = []
        else:
            current_map.append(line.strip())
    all_maps.append(current_map)


ROBOT_SYMBOL = '@'
PATH_SYMBOL = '.'
CRYSTAL_SYMBOL = '#'
SHELTER_SYMBOL = 'S'

def get_starting_coordinates(map):
    coordinates = set()
    for idx, char in enumerate(map[1]):
        if char == ROBOT_SYMBOL:
            coordinates.add((1, idx))
    return coordinates

def get_valid_next_steps(map, coordinates):
    possible_next_steps = set()

    x, y = coordinates
    up = (x - 1, y)
    down = (x + 1, y)
    right = (x, y + 1)
    left = (x, y - 1)

    for x, y in [up, down, right, left]:
        if map[x][y] != CRYSTAL_SYMBOL:
            possible_next_steps.add((x, y))

    return possible_next_steps


def get_shortest_path_length(map, start):
    start_x, start_y = start
    if map[start_x][start_y] == SHELTER_SYMBOL:
        return 0

    next = set([start])
    seen = set([start])
    count = 0
    found_shelter = False

    while True:
        connected = set()
        for pair in next:
            if map[pair[0]][pair[1]] == SHELTER_SYMBOL:
                found_shelter = True
                break
            connected.update(get_valid_next_steps(map, pair))
        if found_shelter:
            break
        count += 1
        next = set({i for i in connected if i not in seen})

        seen.update(connected)

    return count


def get_total_steps(map):
    robot_starts = get_starting_coordinates(map)
    steps = 0
    for start in robot_starts:
        steps += get_shortest_path_length(map, start)
    return steps


product = 1
for map in all_maps:
    product *= get_total_steps(map)
print(product)      # Part 1 complete, no hints!






