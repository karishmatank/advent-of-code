import numpy as np

"""
Given a set of location instructions, can we figure out where the shovel is located?
Input: Directions (str)
Output: Tuple of coordinates (two numbers)
Rules:
- Looks like there are 3 different types of instructions:
    - "<node> is at <X>,<Y>" -> Direct coordinates, where X and Y are integers
    - "<node> is <(+/-)dirX>,<(+/-)dirY> from <node_r>" -> Relative to a given node_r
    - "<node> is between <node1> and <node2>" -> Is exactly in between two nodes (node1 and node2)
- "Relative to a given node" means that we take the dirX and dirY and add to the X and Y of the node, respectively
- "Exactly in between two nodes" means that we find the midpoint between both nodes' X values and Y values respectively
    - Ex: midpoint between (1, 2) and (3, 6) -> X = (1 + 3) / 2 = 2, Y = (2 + 6) / 2 = 4 => (2, 4)
- The shovel is denoted by the node named SHOVEL
- All numbers provided look to be integers, no need to worry about floats
- A node can have more than one instruction
- Not all nodes will have their own instructions- some will just be located within the instructions of others

Data structures:
- Dict
    - Read in location instructions, key = <node>, value is list of instructions (everything after initial "is")
    - Keep a separate dict that stores known coordinates to avoid duplicate lookups as we parse through


High level ideas:
- Start with SHOVEL's instructions, and then work recursively from there to find coordinates for nodes referenced in instructions
- Based on all instructions, start with "at" instructions with clear coordinates. Keep looping through all instructions to
  find new coordinates for nodes that didn't previously have "at" instructions but that have "from" instructions that we can
  infer new coordinates from. Keep going until we find SHOVEL's coordinates.
    - This might be wasteful as we're told we have a lot of unnecessary instructions in the problem statement

Algorithm:
`get_location`
Input: ID (string), instructions (dict), coordinates(dict), path(list)
Output: Tuple (two integers)
Steps:
- Look up the ID in `coordinates` -> if it exists, return the coordinates
- Look up the ID in the instructions
- For every instruction:
    - If any of the instructions have the word "from":
        - Parse out dirX, dirY and node_r
        - If node_r is in the path (we've already visited it)
            - Continue to next instruction
        - Get location for node_r -> `get_location`
        - Apply dirX and dirY to the location, place new coordinate in `coordinates`, and return as a tuple
    - Else if it's a "between" instruction:
        - Parse out node1 and node2
        - Get location for node1 and node2 -> `get_location` two calls
        - Get midpoint between both X and Y values, place new coordinate in `coordinates`, and return as a tuple
    - [Attempted for part 2] Else if it's a "twice" instruction:
        - Parse out the further and shorter node
        - Get their locations
        - Node x = shorter x - (further x - shorter x)
        - Node y = shorter y - (further y - shorter y)
        - Place new coordinate in `coordinates` and return as a tuple

Main:
- Create new dict `instructions`
- Create new dict `coordinates`
- For each line in the file:
    - Parse node from instructions
    - If instruction has the word "at":
        - Parse out coordinates of that instruction + convert to integers
        - Create tuple in order of appearance
        - Add tuple to `coordinates`
    - Else
        - Populate instruction in `instructions` -> key = node, value = list of instructions
        - We can flip the instruction if the instruction is a "from" instruction:
            - Ex: If we see 'A is +326,-1 from B', we know as a result that B is -326,+1 from A
        - [Added for part 2] If the instruction is a "between" instruction, we also need to extract info from that:
            - We'll create a new instruction called "twice"
            - Ex: A is between B and C -> B is twice to C as A, C is twice to B as A
- Call `get_location` for id "SHOVEL"
- Return location
"""

def get_location(id, instructions, coordinates, path):
    path = path + [id]

    # print('Current path: ' + ' -> '.join(path))

    if id in coordinates:
        # print(f"Found coordinates for {id}: {coordinates[id]}")

        return coordinates[id]

    # print(f"All instructions for {id}: {instructions.get(id, [])}")

    for instruction in instructions.get(id, []):
        if "from" in instruction:
            directions, reference = instruction.split(' from ')

            if reference in path:
                continue

            dirX, dirY = directions.split(',')
            refX, refY = get_location(reference, instructions, coordinates, path)
            if refX == None or refY == None:
                continue
            new_coordinate = (refX + int(dirX), refY + int(dirY))
            coordinates[id] = new_coordinate
            return new_coordinate
        elif "between" in instruction:
            node1, node2 = instruction.replace('between ', '').split(' and ', 1)
            if node1 in path or node2 in path:
                continue

            X1, Y1 = get_location(node1, instructions, coordinates, path)
            X2, Y2 = get_location(node2, instructions, coordinates, path)

            # if X2 is not None and X1 is None:
            #     # Retry finding X1 and X2
            #     X1, Y1 = get_location(node1, instructions, coordinates, path)

            if X1 == None or Y1 == None or X2 == None or Y2 == None:
                continue

            midX = (X1 + X2) / 2
            midY = (Y1 + Y2) / 2
            new_coordinate = (midX, midY)
            coordinates[id] = new_coordinate
            return new_coordinate
        # elif "twice" in instruction:
        #     further, shorter = instruction.replace('twice to ', '').split(' as ', 1)
        #     if further in path or shorter in path:
        #         continue

        #     furtherX, furtherY = get_location(further, instructions, coordinates, path)
        #     shorterX, shorterY = get_location(shorter, instructions, coordinates, path)

        #     # if shorterX is not None and furtherX is None:
        #     #     # Retry finding further
        #     #     furtherX, furtherY = get_location(further, instructions, coordinates, path)

        #     if furtherX == None or shorterX == None or furtherY == None or shorterY == None:
        #         continue

        #     newX = shorterX - (furtherX - shorterX)
        #     newY = shorterY - (furtherY - shorterY)
        #     new_coordinate = (newX, newY)
        #     coordinates[id] = new_coordinate
        #     return new_coordinate


    # Couldn't find any instructions
    return None, None

instructions = {}
coordinates = {}
with open('day_7.txt', 'r') as file:
    for line in file:
        node, instruction = line.strip().split(' is ', maxsplit=1)
        if 'at' in instruction:
            x, y = instruction.strip(' at').split(',')
            coordinates[node] = (int(x), int(y))
        else:
            instructions.setdefault(node, [])
            instructions[node].append(instruction)

            # Flip the instruction if it is a "from" instruction
            if "from" in instruction:
                directions, reference = instruction.split(' from ')
                dirX, dirY = directions.split(',')
                dirX = dirX.replace('+', '-') if '+' in dirX else dirX.replace('-', '+')
                dirY = dirY.replace('+', '-') if '+' in dirY else dirY.replace('-', '+')
                instructions.setdefault(reference, [])
                instructions[reference].append(f"{dirX},{dirY} from {node}")

            # Added for part 2:
            # Otherwise, we have a between instruction that we'll convert to the new "twice" instruction
            else:
                end1, end2 = instruction.strip('between ').split(' and ', 1)
                instructions.setdefault(end1, [])
                instructions.setdefault(end2, [])
                instructions[end1].append(f"twice to {end2} as {node}")
                instructions[end2].append(f"twice to {end1} as {node}")



print(get_location('SHOVEL', instructions, coordinates, []))  # Part 1 complete!




"""
For part 2, I started to amend the code above to try to add in additional parsing for the "between" instructions when reading
the data in as I originally had not done that for part 1 (I had only flipped the "from" instructions when I was reading the data in)
You'll see in the code above that I created a new "twice" instruction to try to flip the "between" instructions.

I'm running into issues however and can't seem to figure it out without attempting to add on many patches for edge cases, such as
retrying a path that previously wasn't successful after trying other paths.

Instead, I'm going to try to just use the original bottom-up approach that I had, where I just try to take the coordinates I have
currently, try to use all instructions to find as many coordinates as I can, and keep looping until I see that I have the
coordinate for X. Let's see if it works:

Algorithm:
- We already have our full initial dict of coordinates and instructions, including all the "flips" I can think of.
- Create a new dictionary `instructions_remaining` that is a shallow copy of `instructions`
  (it's fine to be shallow, we won't mutate the nested lists)
- Create empty list `found`
- Until we find 'X' in `coordinates`:
    - For each node, instruction list in `instructions_remaining`:
        - For each instruction in the instruction list:
            - If any of the instructions have the word "from":
                - Parse out dirX, dirY and node_r
                - If node_r is not in `coordinates`
                    - Continue to next instruction
                - Get coordinates for node_r
                - Apply dirX and dirY to the coordinates, place new coordinate for node in `coordinates`
                - Add `node` to end of `found`
                - Break out of inner loop
            - Else if it's a "between" instruction:
                - Parse out node1 and node2
                - If either node1 or node2 are not in `coordinates`
                    - Continue
                - Get midpoint between both X and Y values, place new coordinate in `coordinates`
                - Add `node` to end of `found`
                - Break out of inner loop
            - Else if it's a "twice" instruction:
                - Parse out the further and shorter node
                - If either further or shorter are not in `coordinates`
                    - Continue
                - Get their locations
                - Node x = shorter x - (further x - shorter x)
                - Node y = shorter y - (further y - shorter y)
                - Place new coordinate in `coordinates`
                - Add `node` to end of `found`
                - Break out of inner loop
    - For each node in `found`
        - Remove node as entry from `instructions_remaining`
    - Reset `found` to empty list
"""

instructions_remaining = instructions.copy()
found = []

while 'X' not in coordinates:
    coordinates_found = len(coordinates.keys())
    for node, instruction_list in instructions_remaining.items():
        for instruction in instruction_list:
            if "from" in instruction:
                directions, reference = instruction.split(' from ')

                if reference not in coordinates:
                    continue

                dirX, dirY = directions.split(',')
                refX, refY = coordinates[reference]

                new_coordinate = (refX + int(dirX), refY + int(dirY))
                coordinates[node] = new_coordinate
                found.append(node)
                break
            elif "between" in instruction:
                node1, node2 = instruction.replace('between ', '').split(' and ', 1)
                if node1 not in coordinates or node2 not in coordinates:
                    continue

                X1, Y1 = coordinates[node1]
                X2, Y2 = coordinates[node2]

                midX = (X1 + X2) / 2
                midY = (Y1 + Y2) / 2
                new_coordinate = (midX, midY)
                coordinates[node] = new_coordinate
                found.append(node)
                break
            elif "twice" in instruction:
                further, shorter = instruction.replace('twice to ', '').split(' as ', 1)
                if further not in coordinates or shorter not in coordinates:
                    continue

                furtherX, furtherY = coordinates[further]
                shorterX, shorterY = coordinates[shorter]

                newX = shorterX - (furtherX - shorterX)
                newY = shorterY - (furtherY - shorterY)
                new_coordinate = (newX, newY)
                coordinates[node] = new_coordinate
                found.append(node)
                break

    for node in found:
        del instructions_remaining[node]

    found = []

    if len(coordinates.keys()) - coordinates_found == 0:
        break

print(coordinates.get('X', "X not found")) # Doesn't work, # of coordinates found stalls

"""
:/
What I didn't realize at first was that my solutions weren't working because I need to solve this as a system of linear
equations...there are many equations that have more than one unknown.

I'm not going to try to do Gauss Jordan elimination by hand, so I'll use a package instead.

Algorithm:
- Re-read the input file from scratch, parsing each input into a list -> `original_instructions`
- Create an empty set `all_nodes` to store names of nodes (strings)
- Create empty lists `equations`
- For each instruction:
    - If the instruction is an "at" instruction:
        - I'll assume that the coordinates are given as (X,Y)
        - Create an equation that looks like [[<node> -> str], [X -> int, Y -> int]]
        - Add <node> to `all_nodes`
    - If the instruction is a "from" instruction:
        - <node> - <reference> = dirX, where dirX (int) and reference come from the instruction directly
        - Create an equation that looks like [[<node> -> str, "-<reference>" -> str], [dirX -> int, dirY -> int]]
        - Add <node> and <reference> to `all_nodes`
    - If the instruction is a "between" instruction:
        - <node> = <end1> + <end2> / 2 ==> 2 * <node> - <end1> - <end2> = 0
        - Create an equation that looks like [["2 * <node>" -> str, "-<end1>" -> str, "-<end2>" -> str], [0, 0]]
        - Add <node>, <end1>, and <end2> to `all_nodes`
    - Append the equation to the end of `equations`

- Craft an A and b set of matrices
    - Create an empty list `A` (this will be a 2D matrix)
    - Create an empty list `b`
    - Create a dictionary out of the `all_nodes` set -> `node_map`
        - key = node
        - value = its assigned index (gleaned from first creating a list out of `all_nodes`)
        - Each node's index in `node_map` will be its column-number in A
    - For each `left`, `right` in equations:
        - Append `right` onto `b`
        - Create a new list `row` with all 0s. Length is the length of the `all_nodes` set
        - For each element of `left`:
            - If there is a '*':
                - Parse out the part before the '*' and turn it into an int -> `factor`
                - `node` is the part after the '*'
            - If there is a '-':
                - `factor` is -1
                - `node` is the part after the '-'
            - Else:
                - `factor` is 1
                - `node` is the element itself
            - Find the index of the node in `node_map` (part after the '*')
            - Set `row` to `factor` at that index
        - Append `row` onto `A`
- Use numpy.linalg.lstsq to solve the matrices
"""

with open('day_7.txt', 'r') as file:
    original_instructions = file.readlines()
original_instructions = [i.strip() for i in original_instructions]

all_nodes = set()
equations = []

for instruction in original_instructions:
    if 'at' in instruction:
        node, coordinates = instruction.split(' is at ')
        x, y = coordinates.split(',')
        equation = [[node], [int(x), int(y)]]
        all_nodes.add(node)
    elif 'from' in instruction:
        node, rest = instruction.split(' is ')
        directions, reference = rest.split(' from ')
        dirX, dirY = directions.split(',')
        equation = [[node, f"-{reference}"], [int(dirX), int(dirY)]]
        all_nodes.update([node, reference])
    else:
        node, rest = instruction.split(' is between ')
        end1, end2 = rest.split(' and ', 1)
        equation = [[f"2 * {node}", f"-{end1}", f"-{end2}"], [0, 0]]
        all_nodes.update([node, end1, end2])
    equations.append(equation)

A = []
b = []

node_map = {node: idx for idx, node in enumerate(list(all_nodes))}
for left, right in equations:
    b.append(right)
    row = [0] * len(all_nodes)
    for element in left:
        if '*' in element:
            factor, node = element.split(' * ')
            factor = int(factor)
        elif '-' in element:
            factor = -1
            node = element.replace('-', '')
        else:
            factor = 1
            node = element

        row[node_map[node]] = factor
    A.append(row)

solution, _, _, _ = np.linalg.lstsq(np.array(A), np.array(b))

print(solution[node_map['X']])  # Part 2 complete after a lot of heartache.......