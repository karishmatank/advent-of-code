from functools import reduce

"""
Starting at a red waypoint, how far does the robot need to travel to traverse the program?

P:

Input:
- string (program)
Output:
- integer (count of positions travelled)
Rules:
- We start at a red waypoint ('r')
- The waypoints appear in a repeating pattern of 'roygbv' -> 'roygbvroygbv...'
- The program dictates the next appearance of each character that the robot must visit
    - Starting at 'r', a program that starts with 'o' means the robot must travel 1 space
    - Starting at 'r', a program that starts with 'yg' means the robot must travel 2 to 'y' and subsequently 1 to 'g'
- Each character in the program represents the next char to visit, from left to right
    - Once we have visited a character, we are done with it and we move to the next char in the string

E:

program: 'obbvb'
start at: 'r'

'roygbv'
move 1 to 'o', path forward looks like 'oygbvr', remaining program 'bbvb'
move 3 to 'b', path forward looks like 'bvroygbv', remaining program 'bvb'
move 6 to next 'b', path forward looks like 'bvroygbv', remaining program 'vb'
move 1 to 'v', path forward is 'vroygbv', remaining program 'b'
move 5 to 'b', remaining program '', stop
1 + 3 + 6 + 1 + 5 = 16


'roygbv'
cursor at 'b'
need to get to 'o'

'b' idx = 4
'o' index = 1 => 6 + 1 - 4 = 3



D:
- "Queue" for the program, but we can model as a simple list- start with first char, end with last
- String - waypoints, fixed at 'roygbv', we'll use modulo to iterate through to find the next char in the program
- Int - count number of steps along the way

A:
- Start with count of 0
- Create `waypoint` string with value 'roygbv'
- Start with `idx` of 0 (current idx of cursor in `waypoint`)
- For each char in the program:
    - Find its index in `waypoint`
    - If the index is < `idx`
        - We have to "wrap around"-> len of `waypoint` + index - `idx` = `spaces_moved`
    - If index matches `idx`
        - `spaces_moved` is len of `waypoint`
    - If index > 'idx'
        - index - `idx` = `spaces_moved`

    We can simplify if block above to:
    - If index > 'idx:
        spaces moved is index - idx
    - Else
        spaces moved is len of `waypoint` + index - idx (index - idx cancels out if index == idx)


    - Add `spaces_moved` to `count`
    - Update `idx` to index
- Return `count`

"""

def count_moves(program):
    count = 0
    waypoint = 'roygbv'
    idx = 0
    for char in program:
        char_idx = waypoint.find(char)
        if char_idx > idx:
            spaces_moved = char_idx - idx
        else:
            spaces_moved = len(waypoint) + char_idx - idx
        count += spaces_moved
        idx = char_idx
    return count

# print(count_moves('obbvb'))
# print(count_moves('roygbv'))
# print(count_moves('vbgyor'))
# print(count_moves('vvvvvv'))


with open('day_2.txt', 'r') as file:
    program = file.readline()

print(count_moves(program))  # Part 1 complete!




"""
roygbv

Count number of each char in the program

We start at a red waypoint.
1. We go to each 'r' first, as that's max distance from the starting red
2. We then go to each 'v', as that's max distance from 'r' (if any 'v' exist)
3. Then each 'b' (if any 'b' exist)
4. Then each 'g'
5. Then each 'y'
6. Then each 'o'

If we are at 'r', each subsequent 'r' = move of 6 (len of `waypoint`)
Then, move to 'v' is move of 5 if 'v' exists, otherwise move of 4 if it doesn't but next letter exists
Each subsequent move to 'v' starting at 'v' is 6
So on...

We can take the counts and create the new program based on what chars exist, then run the new program through
part 1 solution
"""

def count_freq(acc, char):
    acc.setdefault(char, 0)
    acc[char] += 1
    return acc

char_freq = reduce(count_freq, program, {})

char_order = 'rvbgyo'
new_program = ''
for char in char_order:
    new_program += char * char_freq.get(char, 0)

print(count_moves(new_program))  # Day 2 complete!