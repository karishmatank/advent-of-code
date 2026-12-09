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






