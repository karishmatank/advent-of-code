"""

Original:
...#..
......
F...F.
L..7..
......
...#..


Revised:
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ

- Corners should always be filled in if there is not an obstruction there:
    - Top left should get F, top right 7, bottom left L, bottom right J
- We can also start by trying to fill in traces around known traces + obstructions
    - Look at each '.' around an obstruction or known trace
    - If there are only 2 directions that a prospective trace can go in, then we know what the trace should be
    - If we can go in more than 2 directions, we don't know, so we keep the trace as '.'
- We may be able to deduce more traces from each successive round of deduction
    - For each trace we lay down, we should check each of the (at most) 9 spots around it that are on the grid
    - If we can lay down a trace there, we should, and then we should check the 9 spots around that new trace
- In the example above, for the symbol at (0, 1), it was originally ., but even after adding the 7 to its right,
    technically we can still move left, right and down
    - However, because there is an F to its left and a 7 to its right, we insert in the - anyway, ignoring the down direction

    More examples:
    ...
    F.F     => the middle coordinate stays unknown, it could be a J, could be a 7
    ...

    ...
    F.J     => the middle coordinate must be -. Could go in any direction theoretically but must go left and right
    ...

    .F.
    ..-     => middle must be L
    ...

Algorithm:

`is_valid_coordinate`
Input: coordinates (`row` and `col`), `board`
Output: Boolean
Steps:
- If `row` is < 0 or >= len of `board`, return False
- If `col` is < 0 or >= len of the first row of `board`, return False
- Return True

`get_possible_directions`
Input: coordinates (`row` and `col`), `board`
Output: Dict (key = "up" or "down" or "left" or "right", value is True or False)
Steps:
- Create a dict `known` with 4 keys "up" or "down" or "left" or "right" with all False values
- Create a dict `all` that matches `known` values
- Get coordinates for each of up, down, left, right from the inputs:
    - Up = (`row` - 1, `col`) -> `up`
    - Down = (`row` + 1, `col`) -> `down`
    - Left = (`row`, `col` - 1) -> `left`
    - Right = (`row`, `col` + 1) -> `right`

- Set `known_directions` to 0

- We can go up if `up` coordinate is valid (`is_valid_coordinate`)
    - If symbol at `up` coordinate is '|', 'F', '7'
        - Switch `known` and `all` values of key 'up' to True, increment `known_directions`
    - If symbol at `up` coordinate is '.'
        - Switch only `all` value to True
- We can go down if `down` coordinate is valid (`is_valid_coordinate`)
    - If symbol at `down` coordinate is '|', 'L', 'J'
        - Switch known` and `all` values of key 'down' to True, increment `known_directions`
    - If symbol at `up` coordinate is '.'
        - Switch only `all` value to True
- We can go left if `left` coordinate is valid (`is_valid_coordinate`)
    - If symbol at `left` coordinate is '-', 'F', 'L'
        - Switch known` and `all` values of key 'left' to True, increment `known_directions`
    - If symbol at `up` coordinate is '.'
        - Switch only `all` value to True
- We can go right if `right` coordinate is valid (`is_valid_coordinate`)
    - If symbol at `right` coordinate is '-', '7', 'J'
        - Switch known` and `all` values of key 'right' to True, increment `known_directions`
    - If symbol at `up` coordinate is '.'
        - Switch only `all` value to True

- If `known_directions` is 2:
    - Return `result`

- If `known_directions` is < 2:
    - Return `all`

- Else:
    - Shouldn't be the case, so raise an error if we get here

`get_new_symbol`
Input: coordinates (`row` and `col`)
Output: string (single char of either '.', '-', '|', 'F', '7', 'J', 'L')
Steps:
- Check which directions we can go in if we are at that coordinate (`r`, `c`) -> `get_possible_directions`
- If we can go in more than 2 directions (# of Trues in values of `directions` > 2)
    - Return '.'
- If we can go up and down only, return '|'
- If we can go up and left only, return 'J'
- If we can go up and right only, return 'L'
- If we can go left and right only, return '-'
- If we can go down and left only, return '7'
- If we can go down and right only, return 'F'

`check_around`
Input: coordinates (`row` and `col`), `board`
Output: None (this mutates the `board`)
Steps:
- Create an empty list `to_check`

- Create a new function `build_queue`
    - Input: `row` and `col`
    - For each `r` from `row` - 1 to `row` + 1 (inclusive):
        - For each `c` from `col` - 1 to `col` + 1 (inclusive):
            - If not `is_valid_coordinate`, continue to next pair
            - If the symbol at coordinate (`r`, `c`) is not '.', continue to next pair of coordinates (nothing to do)
            - Otherwise, add (`r`, `c`) to `to_check

- Call `build_queue` to populate our `to_check` list, with `row` and `col` as inputs

- While length of `to_check`is > 0:
    - Pop off 0th element of `to_check` -> `r`, `c`
    - Record current symbol at coordinate (`r`, `c`) -> `old_symbol`. Should just be '.'
    - Get the new symbol for coordinate (`r`, `c`) -> `get_new_symbol`
    - Update symbol for coordinate (`r`, `c`) in `board` to the new symbol
    - If the symbol changed from what it was previously:
        - (We need to check the spaces around those coordinates)
        - Call `build_queue` to add the spaces around `r` and `c` to `to_check` so we can check those squares given the change
        - (I previously did the above using recursion but it hit its recursion limit)

`calculate_print_time`
Input: board (2d list)
Output: int
Steps:
- Set `total_time` to 0
- Set BASE to { '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13 }
- For a row_idx, row in board:
    - For a col_idx, char in row:
        - Find base price for the char in `BASE`
        - If base price doesn't exist
            - Continue to next char
        - `factor` is 1 + `row_idx` + 1000 * `col_idx`
        - Multiple base price by `factor` and add to `total_time`
- Return `total_time`


Main:
- With the input, create a new list of lists -> `board`
    - Each element of `board` is a row- a line in the input
    - Each element of `board` is a list itself whose elements are the individual chars at each position
- Set `max_col_idx` to len of the first row
- Set `max_row_idx` to len of entire board
- For each corner (combos of 0, max_col_idx and max_row_idx):
    - Fill in top left with 'F' if it is currently '.'
    - Fill in top right with '7' if it is currently '.'
    - Fill in bottom left with 'L' if it is currently '.'
    - Fill in bottom right with 'J' if it is currently '.'
(I'll just iterate through all rows and cols instead of trying to pick apart which ones have symbols)
- For each row_idx:
    - For each col_idx:
        - If the char is not '.', check the spaces around the char to see if we can infer trace -> `check_around`

(Once we have our board, we need to calculate print times)
- Call `calculate_print_time` on `board` and return result

"""

def is_valid_coordinate(coordinates, board):
    row, col = coordinates
    if row < 0 or row >= len(board):
        return False
    if col < 0 or col >= len(board[0]):
        return False
    return True

def get_possible_directions(coordinates, board):
    row, col = coordinates
    known = { "up": False, "down": False, "left": False, "right": False }
    all = { "up": False, "down": False, "left": False, "right": False }
    coord_by_dir = {
        "up": (row - 1, col) if is_valid_coordinate((row - 1, col), board) else None,
        "down": (row + 1, col) if is_valid_coordinate((row + 1, col), board) else None,
        "left": (row, col - 1) if is_valid_coordinate((row, col - 1), board) else None,
        "right": (row, col + 1) if is_valid_coordinate((row, col + 1), board) else None
    }
    allowed_known_traces_per_dir = {
        "up": ('|', 'F', '7'),
        "down": ('|', 'L', 'J'),
        "left": ('-', 'F', 'L'),
        "right": ('-', '7', 'J')
    }

    known_directions = 0

    for dir, dir_coord in coord_by_dir.items():
        if dir_coord is not None:
            row, col = dir_coord
            if board[row][col] in allowed_known_traces_per_dir[dir]:
                known[dir] = True
                all[dir] = True
                known_directions += 1
            elif board[row][col] == '.':
                all[dir] = True

    if known_directions == 2:
        return known
    if known_directions < 2:
        return all
    raise Exception(f'Too many known directions for coordinates {coordinates}')


def get_new_symbol(coordinates, board):
    directions = get_possible_directions(coordinates, board)
    dir_count = len([d for d in directions.values() if d])
    if dir_count > 2:
        return '.'
    match directions:
        case {'up': True, 'down': True, 'left': False, 'right': False}:
            return '|'
        case {'up': True, 'down': False, 'left': True, 'right': False}:
            return 'J'
        case {'up': True, 'down': False, 'left': False, 'right': True}:
            return 'L'
        case {'up': False, 'down': False, 'left': True, 'right': True}:
            return '-'
        case {'up': False, 'down': True, 'left': True, 'right': False}:
            return '7'
        case {'up': False, 'down': True, 'left': False, 'right': True}:
            return 'F'
        case _:
            raise Exception(f'Invalid set of directions passed through: {directions} for coordinates {coordinates}')


def check_around(coordinates, board):
    row, col = coordinates
    to_check = []

    def build_queue(row, col):
        for r in range(row - 1, row + 2):
            for c in range(col - 1, col + 2):
                if not is_valid_coordinate((r, c), board):
                    continue
                if board[r][c] != '.':
                    continue

                to_check.append((r, c))

    build_queue(row, col)

    while len(to_check) > 0:
        r, c = to_check.pop(0)
        old_symbol = board[r][c] # Should just be '.'
        new_symbol = get_new_symbol((r, c), board)
        board[r][c] = new_symbol

        if old_symbol != new_symbol:
            build_queue(r, c)


def calculate_print_time(board):
    total_time = 0
    BASE = { '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13 }
    for row_idx, row in enumerate(board):
        for col_idx, char in enumerate(row):
            base_price = BASE.get(char)
            if base_price is None:
                continue
            factor = 1 + row_idx + (1000 * col_idx)
            total_time += factor * base_price
    return total_time


with open('day_9.txt', 'r') as file:
    board = file.readlines()
board = [list(row.strip()) for row in board]

max_col_idx = len(board[0]) - 1
max_row_idx = len(board) - 1

board[0][0] = 'F' if board[0][0] == '.' else board[0][0]
board[0][max_col_idx] = '7' if board[0][max_col_idx] == '.' else board[0][max_col_idx]
board[max_row_idx][0] = 'L' if board[max_row_idx][0] == '.' else board[max_row_idx][0]
board[max_row_idx][max_col_idx] = 'J' if board[max_row_idx][max_col_idx] == '.' else board[max_row_idx][max_col_idx]

for row_idx in range(0, max_row_idx + 1):
    for col_idx in range(0, max_col_idx + 1):
        if board[row_idx][col_idx] != '.':
            check_around((row_idx, col_idx), board)

# print('\n'.join([''.join(row) for row in board]))
print(calculate_print_time(board))  # Part 1 complete, no hints this time!


# print(get_new_symbol((0, 0), board) == 'F')
# print(get_new_symbol((0, 1), board) == '.') # Won't be '-' just yet, this is only one round off original board
# print(get_new_symbol((0, 2), board) == '7')
# print(get_new_symbol((0, 4), board) == 'F')
# print(get_new_symbol((0, 5), board) == '7')
# print(get_new_symbol((1, 0), board) == 'L')
# print(get_new_symbol((1, 1), board) == '.')
# print(get_new_symbol((4, 0), board) == 'F')
# print(get_new_symbol((5, 0), board) == 'L')
# print(get_new_symbol((5, 5), board) == 'J')


# print(get_possible_directions((0, 0), board) == {'up': False, 'down': True, 'left': False, 'right': True})
# print(get_possible_directions((5, 0), board) == {'up': True, 'down': False, 'left': False, 'right': True})
# print(get_possible_directions((0, 5), board) == {'up': False, 'down': True, 'left': True, 'right': False})
# print(get_possible_directions((5, 5), board) == {'up': True, 'down': False, 'left': True, 'right': False})
# print(get_possible_directions((2, 1), board) == {'up': True, 'down': True, 'left': True, 'right': True})
# print(get_possible_directions((2, 3), board) == {'up': True, 'down': False, 'left': True, 'right': False})
# print(get_possible_directions((4, 3), board) == {'up': True, 'down': False, 'left': True, 'right': True})


# print(is_valid_coordinate((0, 0), board) == True)
# print(is_valid_coordinate((5, 0), board) == True)
# print(is_valid_coordinate((6, 0), board) == False)
# print(is_valid_coordinate((-1, 0), board) == False)
# print(is_valid_coordinate((0, 6), board) == False)
# print(is_valid_coordinate((0, -1), board) == False)





"""
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ

|
v

(1, 1) has to be a 7
- It must be open to the left because there's an L to its left
- From there, it can either go left to right (-) or left to down (7)
- If we try -, that means (1, 2) must be a J as it has a known to its left (the new -) and to its north (7)
- However, that creates:
    F-7
    L-J
    which is a small loop
- Therefore, (1, 1) has to be a 7

F-7#F7
L7....
F..JF.
L..7..
F.....
L-J#LJ

|
v

We now know that (2, 1) has to be a J
- Its north is now a 7, which means it has to be open to the top
- Its left is an F which means it has to be open to the left

F-7#F7
L7....
FJ.JF.
L..7..
F.....
L-J#LJ

|
v

I then messed around and tried to insert a few random steps:
- (3, 1) turns to - (it could also be '7')
- That means (3, 2) must be - as it has a - to its left and 7 to its right
- I picked 'J' at (4, 3)- it it either a J or L as it has a 7 above and a # below
- That means (4, 2) must be an F beacuse it has a J to its right and J below
- This then flows to (4, 0), which dumps us at (4, 1) with nowhere to go as we an F at (4, 2) that we can't access and
  a - at (3, 2) and (5, 2) that we can't access either so this path is invalid

(bad!)
F-7#F7
L7....
FJ.JF.
L--7..
F.FJ..
L-J#LJ

So then we can go back to where we inserted 'J' at (4, 3) and insert the next option of 'L'
For now I'll leave the illustration here, but we can try to navigate through the graph and record the nodes we've already
visited, trying different paths and reaching dead ends, backtracking if so.


We can think of the board as an undirected graph:
- We'll never have connections to the # nodes, but we need to know where they are so we know we can't visit them
- Otherwise, all nodes that have any other symbol need to have exactly 2 connections after we're done
- Ex: If a node (0, 0) has value 'F', it has a connection with (0, 1) and with (1, 0). It can't have any more connections


How do we detect a loop?
- If we start at (0, 0), pick a random direction to go through, and end up traversing fewer nodes than the number of nodes
  in our graph that are not #, there's a loop somewhere


High-level ideas:
1. Start at (0, 0) and pick a direction to move in. Record each coordinate tuple we cross as we traverse the path, being sure to
move in "one direction". If we encounter a '.', figure out what directions we can move in that don't backtrack and choose one
of those directions to continue traversing. If we encounter a tuple we've already visited or encounter a tuple that has no valid
remaining moves, the path is not valid, and we should backtrack to the last decision made at a '.' coordinate. If we arrive at
(0, 0) and have traversed every single non # coordinate, we've successfully completed the board.
2. Pick a '.' in the graph. Create a copy of the board and choose a symbol to place there based on valid directions. Then,
run our work from part 1 to see how much of the board we can fill as a result. If we encounter an invalid board
(we reach a step where we can't validly fill in a '.' square), try another direction. Repeat this until all '.' are filled.
Check to make sure we can traverse every single non # coordinate in a single loop, otherwise backtrack and try again.

    An earlier algorithm went with the first idea, which worked for the tests but was impossibly long for the actual input.
    I've since revised it to try the second idea.

    I then went with the second idea, which worked too, but still was extremely inefficient for larger inputs. The hint that
    I ended up getting was that it was likely that way because if an earlier choice for '.' was bad, it compounded on
    larger inputs, which made the search more inefficient.

    I then received a hint around focusing on '.' spaces that have one of two options. If we try one option and try to
    use our part 1 solution to fill other spaces, do we cause a closed loop? If so, we now know that the second option is
    the correct char at that square. So I'll put together another high-level idea:

3. For each '.', find possible traces given the info around them. Use one of those options
   to fill the cell and use the part 1 solution to fill the rest of the board as much as possible. Once we do so, check to
   see whether we've created a loop that doesn't use up every single space on the board or ran into an contradiction where
   no shape fits a given cell down the line. If so, the option we chose for the cell is wrong, and we throw out the option.
   If not, we move on without committing to the option we chose. If we've tried all options and are left with more than 1
   that doesn't cause issues, we move on to the next '.' cell. Keep repeating until the board doesn't change. If we still have
   '.' left over, guess and repeat the process (may still have some recursion but should be lighter than before).



Algorithm:

`get_new_coordinates`
Input: coordinates (tuple of ints), `direction` (string, one of 'up', 'down', 'left', 'right')
Output: tuple of ints
Steps:
- If 'up', coordinates are (`current_coordinates` x - 1, `current_coordinates` y)
- If 'down', coordinates are (`current_coordinates` x + 1, `current_coordinates` y)
- If 'left', coordinates are (`current_coordinates` x, `current_coordinates` y - 1)
- If 'right', coordinates are (`current_coordinates` x, `current_coordinates` y + 1)
- Return the new coordinates

`find_known_directions`
Input: `board`, `coordinates`, `directions`
Output: string, one of 'up', 'down', 'left', 'right'
Steps:
- Create set `known`
- For direction in `directions`
    - Get coordinate for that direction -> `get_new_coordinates`
    - If `board` at those direction's coordinates is in ('-', '|', 'F', 'J', 'L', '7'), add `direction` to `known`
- Return `known`

`find_valid_char`
Input: `dir1`, `dir2`
Output: string (char)
Steps:
    - Create a dictionary to map each char to its two directions
        { fset('left', 'right'): '-', fset('up', 'down'): '|', fset('down', 'right'): 'F', fset('up', 'left'): 'J', fset('up', 'right'): 'L', fset('left', 'down'): '7' }
    - Return the value from the dict for the frozenset with dir1 and dir2


`get_all_valid_traces`
Input: `coordinates`, `board`
Output:
Steps:
- Figure out what directions we can travel in -> `get_possible_directions`
- Remove the direction that marks where the known coordinate is
    - Use `find_known_directions` to get directions to remove
    - Ex:
        F-7
        L..
        F..

        If we pick (1, 1), `get_possible_directions` will return {'left', 'right', 'down'}, but we should remove 'left'
        as the known 'L' is there
        After this step, possible directions should be {'right', 'down'}, and known direction is 'left'

- If there are 3+ known directions:
    - Path is infeasible, return an empty set

- If there are no known directions, return a set with one char '.'

- If there are 2 known directions:
    - Find the char that would satisfy both known directions -> `find_valid_char`
    - Return a set with that one char

- Create a new empty set `possible_chars`
- For each possible direction:
    - Find the char that would satisfy both the chosen direction + known direction -> `find_valid_char`
    - If char is None, raise an Exception
    - Add char to `possible_chars`
- Return `possible_chars`


`fill_without_guesses`
Input: `board`
Output: completed copy of `board` (separate, does not mutate `board`)
Steps:
- Create a deep copy of the `board` -> `snapshot`
- Until we reach a break condition:
    - Get all coordinates in `board` that have '.' chars -> `unknown_coordinates`
    - For each row_idx, col_idx in `unknown_coordinates`:
        - If it is no longer '.', move on to next set of coordinates
        - Find all possible traces that can fit into the cell -> `get_all_valid_traces`
        - If possible traces only has no elements
            - return None
        - If possible traces has one element '.'
            - move onto the next set of coordinates
        - Create dict of `valid_traces`, key is trace, value is prospective board
        - For each trace:
            - Create a deep copy of `board` -> `board_copy`
            - Place the trace at the coordinates (mutate `board_copy`)
            - Run `check_around` to try to fill as much of `board_copy` as possible
                - If we run into an issue (exception raised), move on to the next possible trace
            - If one loop but not all # coordinates part of that loop -> `catch_small_loop`
                - Move on to the next trace
            - For each square we just change after running `check_around`, check for small loops too
                - Break if we find a small loop
            - Add trace to `valid_traces` with value as `board_copy`
        - If no options in `valid_traces`
            - Return None
        - If only one option in `valid_traces`
            - Reassign `board` to the value of the trace in `valid_traces`
    - If `board` didn't change (it matches `snapshot`):
        - Break
    - Else, reassign `snapshot` to the new deep copy of `board`
- Return `board`

`find_unknown`
Input: `board`
Output: tuple of ints
Steps:
- For each row_idx, row in `board`
    - For each col_idx, char in row
        - If char is '.':
            - Get all possible chars at that coordinate -> `get_all_valid_traces`
            - If possible chars is not just a single set of just '.', return (row_idx, col_idx)
- Return None


`fill_board`
Input: `board`
Output: completed copy of `board` (separate, does not mutate `board`)
- Call `fill_without_guesses`, if result is not None, reassign `board` with the output
- Check whether board is full (no '.' coordinates)
    - If it is and it forms one complete loop (`is_complete_path`), return `board`
    - If not, we have to guess one space and try again
        - Loop through the board to find the first '.' and capture its coordinates -> `find_unknown`
        - If can't find a first '.', return None
        - Get all possible chars at that coordinate -> `get_all_valid_traces`
        - For each possible char:
            - Create a deep copy of `board` -> `board_copy`
            - Fill `board_copy` with char at selected coordinate
            - Call `fill_board` with `board_copy` -> `new_board`
            - If `new_board` is not None, return `new_board`
- Return None



Main:
- Precompute all coordinates that a single loop around the board must visit
    - Create new set `ALL_VISITABLE_COORDS`
    - For each row_idx, row in `board`
        - For each col_idx, char in row
            - If char is not '#', add (row_idx, col_idx) to `ALL_VISITABLE_COORDS`
- Precompute DIRECTION_MAP_TO_CHAR
- Call `fill_board`, pass in `board` from global scope (answer to part 1)
"""


ALL_VISITABLE_COORDS = set()
for row_idx, row in enumerate(board):
    for col_idx, char in enumerate(row):
        if char != '#':
            ALL_VISITABLE_COORDS.add((row_idx, col_idx))


DIRECTION_MAP_TO_CHAR = {
    '-': set(['left', 'right']),
    '|': set(['up', 'down']),
    'F': set(['down', 'right']),
    'J': set(['up', 'left']),
    'L': set(['up', 'right']),
    '7': set(['left', 'down'])
}


def get_new_coordinates(coordinates, direction):
    x, y = coordinates

    match direction:
        case 'up':
            return (x - 1, y)
        case 'down':
            return (x + 1, y)
        case 'left':
            return (x, y - 1)
        case 'right':
            return (x, y + 1)
        case _:
            raise Exception('Invalid direction')


def find_known_directions(board, coordinates, directions):
    known = set()
    for direction in directions:
        new_x, new_y = get_new_coordinates(coordinates, direction)
        if board[new_x][new_y] in ('-', '|', 'F', 'J', 'L', '7'):
            known.add(direction)
    return known


def find_valid_char(dir1, dir2):
    dir_set = set([dir1, dir2])
    for char, dirs in DIRECTION_MAP_TO_CHAR.items():
        if dirs == dir_set:
            return char


def get_all_valid_traces(coordinates, board):
    possible_dirs = set([dir for dir, is_possible in get_possible_directions(coordinates, board).items() if is_possible])
    known_directions = find_known_directions(board, coordinates, possible_dirs)
    if len(known_directions) >= 3:
        return set()
    if len(known_directions) == 0:
        return set(['.'])
    if len(known_directions) == 2:
        char = find_valid_char(*list(known_directions))
        return set([char])

    known_dir = known_directions.pop()
    possible_dirs.remove(known_dir)
    possible_chars = set()
    for direction in possible_dirs:
        char = find_valid_char(known_dir, direction)
        if not char:
            raise Exception('Could not find valid char')
        possible_chars.add(char)
    return possible_chars

def is_board_full(board):
    for row in board:
        for char in row:
            if char == '.':
                return False
    return True

def find_valid_dirs(char):
    return DIRECTION_MAP_TO_CHAR.get(char)

def get_next_step(current_coordinates, prior_coordinates, board):
    possible_dir = find_valid_dirs(board[current_coordinates[0]][current_coordinates[1]])
    for direction in possible_dir:
        new_coordinates = get_new_coordinates(current_coordinates, direction)
        if new_coordinates != prior_coordinates:
            return new_coordinates
    return None


def catch_small_loop(board, start, seen=None):
    if seen is None:
        seen = set()
    visited = set()
    current = start
    prior = None

    while True:
        if current in visited:
            return True
        visited.add(current)
        seen.add(current)

        if board[current[0]][current[1]] == '.':
            return False

        next = get_next_step(current, prior, board)
        if not next:
            return False

        prior, current = current, next


def fill_without_guesses(board):
    snapshot = [row[:] for row in board]
    while True:
        unknown_coordinates = [(idx_row, idx_col)
                               for idx_row, row in enumerate(board)
                               for idx_col, char in enumerate(row)
                               if char == '.']
        for idx_row, idx_col in unknown_coordinates:
            if board[idx_row][idx_col] != '.':
                continue

            possible_traces = get_all_valid_traces((idx_row, idx_col), board)
            if len(possible_traces) == 0:
                return None
            if len(possible_traces) == 1 and '.' in possible_traces:
                continue

            valid_traces = dict()
            for trace in possible_traces:
                board_copy = [row[:] for row in board]
                board_copy[idx_row][idx_col] = trace

                snapshot_temp = [row[:] for row in board_copy]

                try:
                    check_around((idx_row, idx_col), board_copy)
                except Exception:
                    continue

                # # Follow a path from where we just placed a new cell. If we can arrive back to where we started
                # if not is_board_full(board_copy) and catch_small_loop(board_copy, (idx_row, idx_col)):
                #     continue

                if not is_board_full(board_copy):
                    seen = set()
                    changed = [
                        (r, c)
                        for r in range(len(board_copy))
                        for c in range(len(board_copy[0]))
                        if board_copy[r][c] != snapshot_temp[r][c]
                    ]
                    if any(catch_small_loop(board_copy, cell, seen) for cell in [(idx_row, idx_col)] + changed if cell not in seen):
                        continue

                valid_traces[trace] = board_copy

            if len(valid_traces.keys()) == 0:
                return None
            if len(valid_traces.keys()) == 1:
                board = list(valid_traces.values())[0]

        if board == snapshot:
            break

        snapshot = [row[:] for row in board]

    return board


def find_unknown(board):
    for idx_row, row in enumerate(board):
        for idx_col, char in enumerate(row):
            if char == '.':
                possible_chars = get_all_valid_traces((idx_row, idx_col), board)
                if possible_chars != set(['.']):
                    return (idx_row, idx_col)
    return None

def is_complete_path(path):
    unique_coordinates = set(path)
    return unique_coordinates == ALL_VISITABLE_COORDS

def get_path(board):
    path = []
    current_coordinates = (0, 0)
    prior_coordinates = None

    while True:
        if current_coordinates in path:
            break
        path.append(current_coordinates)

        if board[current_coordinates[0]][current_coordinates[1]] == '.':
            return []

        next_coordinates = get_next_step(current_coordinates, prior_coordinates, board)
        if not next_coordinates:
            break

        prior_coordinates = current_coordinates
        current_coordinates = next_coordinates

    return path


def fill_board(board):
    result = fill_without_guesses(board)
    if result:
        board = result
    if is_board_full(board) and is_complete_path(get_path(board)):
        return board
    else:
        start = find_unknown(board)
        if not start:
            return None
        possible_chars = get_all_valid_traces(start, board)
        for char in possible_chars:
            board_copy = [row[:] for row in board]
            board_copy[start[0]][start[1]] = char
            new_board = fill_board(board_copy)
            if new_board:
                return new_board
    return None


# print('\n'.join([''.join(row) for row in fill_board(board)]))
board = fill_board(board)
print(calculate_print_time(board))  # Part 2 complete, I'm very tired




















# Old approaches and code:


"""
`get_possible_steps`
Input: `current_coordinates` (tuple of ints), `prior_coordinates` (tuple of ints or None), `board`
Output: set of possible directions
Steps:
- Get possible directions that we can move in from `current_coordinates` -> `get_possible_directions`
- Turn possible directions into a set `possible_dir` -> keys from return value of `get_possible_directions` where value is True
- From `possible_dir`, remove the direction that we came from:
    - If `prior_coordinates` is not None, compare x and y of `prior_coordinates` and `current_coordinates`
    - If `prior_coordinates` x is 1 less than `current_coordinates` x and both y values match, remove 'up'
    - If `prior_coordinates` x is 1 more than `current_coordinates` x and both y values match, remove 'down'
    - If x values match and `prior_coordinates` y is 1 less than `current_coordinates` y, remove 'left'
    - If x values match and `prior_coordinates` y is 1 more than `current_coordinates` y, remove 'right'
- Return `possible_dir`


`is_complete_path` (check if path covers every single non # space in board)
Input: `path` (list of tuples)
Output: boolean
Steps:
- Create set out of `path` -> `unique_coordinates`
- Return True if `unique_coordinates` matches `ALL_VISITABLE_COORDS`, else False

`get_new_coordinates`
Input: coordinates (tuple of ints), `direction` (string, one of 'up', 'down', 'left', 'right')
Output: tuple of ints
Steps:
- If 'up', coordinates are (`current_coordinates` x - 1, `current_coordinates` y)
- If 'down', coordinates are (`current_coordinates` x + 1, `current_coordinates` y)
- If 'left', coordinates are (`current_coordinates` x, `current_coordinates` y - 1)
- If 'right', coordinates are (`current_coordinates` x, `current_coordinates` y + 1)
- Return the new coordinates

`traverse_graph`
Input: `current_coordinates` (tuple of ints), `prior_coordinates` (tuple of ints or None), `board`, `path` (list of tuples)
Output: valid path of coordinates or empty list
Steps:
- Until we reach a break condition:
    - If `current_coordinates` is in `path`
        - If path is complete (`is_complete_path`):
            - Return `path`
        - Else
            - Return empty list
    - Add `current_coordinates` to the end of `path`
    - Get possible next steps from the current coordinates -> `get_possible_steps`
    - If no possible next steps (set is empty)
        - Return empty list
    - If one possible next step
        - Get coordinates for that next step -> `get_new_coordinates`
        - Set `prior_coordinates` to value of `current_coordinates`
        - Set `current_coordinate` to coordinates for next step
    - If more than one possible next step
        - For each possible step:
            - Get coordinates for next step -> `get_new_coordinates`
            - Get back resulting path after trying each step ->
                `traverse_graph(new coordinates, `current_coordinates` `board`, copy of `path`)` -> `result_path`
            - If there is a non-empty `result_path`:
                - Return `result_path`
        - If no paths worked out, return empty list


Main:
- Precompute all coordinates that a single loop around the board must visit
    - Create new set `ALL_VISITABLE_COORDS`
    - For each row_idx, row in `board`
        - For each col_idx, char in row
            - If char is not '#', add (row_idx, col_idx) to `ALL_VISITABLE_COORDS`

- Start traversing the graph at (0, 0) -> `traverse_graph`

"""

# ALL_VISITABLE_COORDS = set()
# for row_idx, row in enumerate(board):
#     for col_idx, char in enumerate(row):
#         if char != '#':
#             ALL_VISITABLE_COORDS.add((row_idx, col_idx))


# def get_direction_to_current(current_coordinates, prior_coordinates):
#     current_x, current_y = current_coordinates
#     prior_x, prior_y = prior_coordinates

#     if (prior_x == current_x - 1 and prior_y == current_y):
#         return 'down'
#     elif (prior_x == current_x + 1 and prior_y == current_y):
#         return 'up'
#     elif (prior_x == current_x and prior_y == current_y - 1):
#         return 'right'
#     elif (prior_x == current_x and prior_y == current_y + 1):
#         return 'left'
#     else:
#         raise Exception('Something strange happened')


# def get_possible_directions(coordinates, board, coming_from_coordinates=None):
#     row, col = coordinates
#     known = { "up": False, "down": False, "left": False, "right": False }
#     all = { "up": False, "down": False, "left": False, "right": False }
#     coord_by_dir = {
#         "up": (row - 1, col) if is_valid_coordinate((row - 1, col), board) else None,
#         "down": (row + 1, col) if is_valid_coordinate((row + 1, col), board) else None,
#         "left": (row, col - 1) if is_valid_coordinate((row, col - 1), board) else None,
#         "right": (row, col + 1) if is_valid_coordinate((row, col + 1), board) else None
#     }
#     allowed_known_traces_per_dir = {
#         "up": ('|', 'F', '7'),
#         "down": ('|', 'L', 'J'),
#         "left": ('-', 'F', 'L'),
#         "right": ('-', '7', 'J')
#     }

#     known_directions = 0

#     for dir, dir_coord in coord_by_dir.items():
#         if dir_coord is not None:
#             row, col = dir_coord
#             if board[row][col] in allowed_known_traces_per_dir[dir]:
#                 known[dir] = True
#                 all[dir] = True
#                 known_directions += 1
#             elif board[row][col] == '.':
#                 all[dir] = True

#     # If we know what coordinates we came from, I'll record that under `known` and increment `known_coordinates`
#     if coming_from_coordinates and known_directions <= 1:
#         direction = get_direction_to_current(coordinates, coming_from_coordinates)

#         match direction:
#             case 'up':
#                 dir_to_record = 'down'
#             case 'down':
#                 dir_to_record = 'up'
#             case 'left':
#                 dir_to_record = 'right'
#             case 'right':
#                 dir_to_record = 'left'

#         if not known[dir_to_record]:
#             known[dir_to_record] = True
#             all[dir_to_record] = True
#             known_directions += 1

#     if known_directions == 2:
#         return known
#     if known_directions < 2:
#         return all
#     raise Exception(f'Too many known directions for coordinates {coordinates}')


# def get_possible_steps(current_coordinates, prior_coordinates, board):
#     possible_dir = set([dir for dir, is_possible in get_possible_directions(current_coordinates, board, prior_coordinates).items() if is_possible])

#     if prior_coordinates is not None:
#         direction = get_direction_to_current(current_coordinates, prior_coordinates)

#         if direction == 'down':
#             possible_dir.remove('up')
#         elif direction == 'up':
#             possible_dir.remove('down')
#         elif direction == 'right':
#             possible_dir.remove('left')
#         elif direction == 'left':
#             possible_dir.remove('right')

#     return possible_dir


# def is_complete_path(path):
#     unique_coordinates = set(path)
#     return unique_coordinates == ALL_VISITABLE_COORDS


# def get_new_coordinates(coordinates, direction):
#     x, y = coordinates

#     match direction:
#         case 'up':
#             return (x - 1, y)
#         case 'down':
#             return (x + 1, y)
#         case 'left':
#             return (x, y - 1)
#         case 'right':
#             return (x, y + 1)
#         case _:
#             raise Exception('Invalid direction')


# def traverse_graph(current_coordinates, prior_coordinates, board, path):
#     # print(f"{current_coordinates=}")
#     # print(f"{prior_coordinates=}")
#     # print(f"{path=}")

#     while True:
#         if current_coordinates in path:
#             if is_complete_path(path):
#                 return path
#             else:
#                 return []

#         path.append(current_coordinates)
#         # print(f"{path=}")

#         possible_next = get_possible_steps(current_coordinates, prior_coordinates, board)

#         if len(possible_next) == 0:
#             return []
#         elif len(possible_next) == 1:
#             prior_coordinates = current_coordinates
#             current_coordinates = get_new_coordinates(current_coordinates, possible_next.pop())
#         else:
#             for direction in possible_next:
#                 new_coordinates =  get_new_coordinates(current_coordinates, direction)
#                 result_path = traverse_graph(new_coordinates, current_coordinates, board, path.copy())
#                 if result_path:
#                     return result_path
#             return []


# print(traverse_graph((0, 0), None, board, []))


# # print(get_possible_steps((0, 0), None, board) == {'down', 'right'})
# # print(get_possible_steps((1, 0), None, board) == {'up', 'right'})
# # print(get_possible_steps((1, 0), (0, 0), board) == {'right'})
# # print(get_possible_steps((1, 1), (1, 0), board) == {'right', 'down'})
# # print(get_possible_steps((2, 1), (1, 1), board) == {'left'})




"""
Algorithm:

`get_new_coordinates`
Input: coordinates (tuple of ints), `direction` (string, one of 'up', 'down', 'left', 'right')
Output: tuple of ints
Steps:
- If 'up', coordinates are (`current_coordinates` x - 1, `current_coordinates` y)
- If 'down', coordinates are (`current_coordinates` x + 1, `current_coordinates` y)
- If 'left', coordinates are (`current_coordinates` x, `current_coordinates` y - 1)
- If 'right', coordinates are (`current_coordinates` x, `current_coordinates` y + 1)
- Return the new coordinates


`get_next_step`
Input: `current_coordinates` (tuple of ints), `prior_coordinates` (tuple of ints), `board`
Output: tuple of ints
Steps:
- Get possible directions that we can move in from `current_coordinates` -> `get_possible_directions`
- Turn possible directions into a set `possible_dir` -> keys from return value of `get_possible_directions` where value is True
- Find the possible coordinates for each direction in `possible_dir`:
    - Call `get_new_coordinates` for each direction, pass in `current_coordinates`
    - If new coordinates don't match `prior_coordinates`, return the new coordinates
- Return None if we get here for some reason


`find_first_unknown`
Input: `board`
Output: tuple of ints
Steps:
- For each row_idx, row in `board`
    - For each col_idx, char in row
        - If char is '.', return (row_idx, col_idx)
- Return None


`find_known_direction`
Input: `board`, `coordinates`, `directions`
Output: string, one of 'up', 'down', 'left', 'right'
Steps:
- For direction in `directions`
    - Get coordinate for that direction -> `get_new_coordinates`
    - If `board` at those direction's coordinates is in ('-', '|', 'F', 'J', 'L', '7'), return `direction`
- Return None


`find_valid_char`
Input: `dir1`, `dir2`
Output: string (char)
Steps:
    - Create a dictionary to map each char to its two directions
        { fset('left', 'right'): '-', fset('up', 'down'): '|', fset('down', 'right'): 'F', fset('up', 'left'): 'J', fset('up', 'right'): 'L', fset('left', 'down'): '7' }
    - Return the value from the dict for the frozenset with dir1 and dir2


`is_board_full`
Input: `board`
Output: boolean
Steps:
- For row in `board`
    - For char in `row`
        - If char is '.', return False
- Return True


`get_path`
Input: `board`
Output: set of coordinate tuples
Steps:
- Create empty list `path`
- Start at (0, 0) -> `current_coordinates`
- Set `prior_coordinates` to None
- Until we are done:
    - If `current_coordinates` in path:
        - Break
    - Add `current_coordinates` to `path`
    - Pick a next step from the `current_coordinates` -> `get_next_step`
    - If not `get_next_step`, break
    - Set `prior_coordinates` to `current_coordinates`
    - Set `current_coordinates` to new set of coordinates
- Return `path`


`is_complete_path` (check if path covers every single non # space in board)
Input: `path` (list of tuples)
Output: boolean
Steps:
- Create set out of `path` -> `unique_coordinates`
- Return True if `unique_coordinates` matches `ALL_VISITABLE_COORDS`, else False


`fill_board`
Input: `board`
Output: completed copy of `board` (separate, does not mutate `board`)
Steps:
- Loop through the board to find the first '.' and capture its coordinates -> `find_first_unknown`
    - If we don't receive coordinates back (receive None), then our board is complete, return `board`
- Figure out what directions we can travel in -> `get_possible_directions`
- Remove the direction that marks where the known coordinate is
    - Use `find_known_direction` to get direction to remove
        - If `find_known_direction` is None, raise Exception, something went wrong for some reason
    - Ex:
        F-7
        L..
        F..

        If we pick (1, 1), `get_possible_directions` will return {'left', 'right', 'down'}, but we should remove 'left'
        as the known 'L' is there
        After this step, possible directions should be {'right', 'down'}, and known direction is 'left'
- For each possible direction:
    - Find the char that would satisfy both the chosen direction + known direction -> `find_valid_char`
        - If char is None, raise an Exception
    - Create a deep copy of `board` -> `board_copy`
    - Place the char at the coordinates (mutate `board_copy`)
    - Run `check_around` to try to fill as much of `board_copy` as possible
        - If we run into an issue (exception raised), move on to the next possible direction
    - If `board_copy` is not full yet (at least one '.' remaining) -> `is_board_full`
        - Return result of calling `fill_board`, pass in `board_copy`
    - Else, if one loop but not all # coordinates part of that loop -> `is_complete_path`
        - Move on to the next possible direction
    - Else, we have a valid board, so return `board_copy`


Main:
- Precompute all coordinates that a single loop around the board must visit
    - Create new set `ALL_VISITABLE_COORDS`
    - For each row_idx, row in `board`
        - For each col_idx, char in row
            - If char is not '#', add (row_idx, col_idx) to `ALL_VISITABLE_COORDS`
- Call `fill_board`, pass in `board` from global scope (answer to part 1)

"""



# ALL_VISITABLE_COORDS = set()
# for row_idx, row in enumerate(board):
#     for col_idx, char in enumerate(row):
#         if char != '#':
#             ALL_VISITABLE_COORDS.add((row_idx, col_idx))


# DIRECTION_MAP_TO_CHAR = {
#     '-': set(['left', 'right']),
#     '|': set(['up', 'down']),
#     'F': set(['down', 'right']),
#     'J': set(['up', 'left']),
#     'L': set(['up', 'right']),
#     '7': set(['left', 'down'])
# }


# def get_new_coordinates(coordinates, direction):
#     x, y = coordinates

#     match direction:
#         case 'up':
#             return (x - 1, y)
#         case 'down':
#             return (x + 1, y)
#         case 'left':
#             return (x, y - 1)
#         case 'right':
#             return (x, y + 1)
#         case _:
#             raise Exception('Invalid direction')


# def get_next_step(current_coordinates, prior_coordinates, board):
#     possible_dir = find_valid_dirs(board[current_coordinates[0]][current_coordinates[1]])
#     for direction in possible_dir:
#         new_coordinates = get_new_coordinates(current_coordinates, direction)
#         if new_coordinates != prior_coordinates:
#             return new_coordinates
#     return None


# def find_first_unknown(board):
#     for row_idx, row in enumerate(board):
#         for col_idx, char in enumerate(row):
#             if char == '.':
#                 return (row_idx, col_idx)
#     return None


# def find_known_direction(board, coordinates, directions):
#     for direction in directions:
#         new_x, new_y = get_new_coordinates(coordinates, direction)
#         if board[new_x][new_y] in ('-', '|', 'F', 'J', 'L', '7'):
#             return direction
#     return None


# def find_valid_char(dir1, dir2):
#     dir_set = set([dir1, dir2])
#     for char, dirs in DIRECTION_MAP_TO_CHAR.items():
#         if dirs == dir_set:
#             return char


# def find_valid_dirs(char):
#     return DIRECTION_MAP_TO_CHAR.get(char)


# def is_board_full(board):
#     for row in board:
#         for char in row:
#             if char == '.':
#                 return False
#     return True


# def get_path(board):
#     path = []
#     current_coordinates = (0, 0)
#     prior_coordinates = None

#     while True:
#         if current_coordinates in path:
#             break
#         path.append(current_coordinates)

#         if board[current_coordinates[0]][current_coordinates[1]] == '.':
#             return []

#         next_coordinates = get_next_step(current_coordinates, prior_coordinates, board)
#         if not next_coordinates:
#             break

#         prior_coordinates = current_coordinates
#         current_coordinates = next_coordinates

#     return path


# # def catch_small_loop(board, start, seen=None):
# #     if seen is None:
# #         seen = set()
# #     visited = set()
# #     current = start
# #     prior = None

# #     while True:
# #         if current in visited:
# #             return True
# #         visited.add(current)
# #         seen.add(current)

# #         if board[current[0]][current[1]] == '.':
# #             return False

# #         nxt = get_next_step(current, prior, board)
# #         if not nxt:
# #             return False

# #         prior, current = current, nxt




# def is_complete_path(path):
#     unique_coordinates = set(path)
#     return unique_coordinates == ALL_VISITABLE_COORDS


# def fill_board(board):
#     start = find_first_unknown(board)
#     if not start:
#         return board

#     possible_dirs = set([dir for dir, is_possible in get_possible_directions(start, board).items() if is_possible])

#     known_dir = find_known_direction(board, start, possible_dirs)
#     if not known_dir:
#         raise Exception('Why is there no known direction?')
#     possible_dirs.remove(known_dir)

#     for direction in possible_dirs:
#         char = find_valid_char(known_dir, direction)
#         if not char:
#             raise Exception('Could not find valid char')

#         board_copy = [row[:] for row in board]
#         board_copy[start[0]][start[1]] = char

#         # # Follow a path from where we just placed a new cell. If we can arrive back to where we started
#         # if not is_board_full(board_copy) and catch_small_loop(board_copy, start):
#         #     continue

#         snapshot = [row[:] for row in board_copy]

#         try:
#             check_around(start, board_copy)
#         except Exception:
#             continue

#         if not is_board_full(board_copy):
#             seen = set()
#             changed = [
#                 (r, c)
#                 for r in range(len(board_copy))
#                 for c in range(len(board_copy[0]))
#                 if board_copy[r][c] != snapshot[r][c]
#             ]
#             if any(catch_small_loop(board_copy, cell, seen) for cell in [start] + changed if cell not in seen):
#                 continue

#         if not is_board_full(board_copy):
#             board_copy = fill_board(board_copy)

#         if not board_copy:
#             continue

#         if not is_complete_path(get_path(board_copy)):
#             continue
#         else:
#             return board_copy

# print('\n'.join([''.join(row) for row in fill_board(board)]))