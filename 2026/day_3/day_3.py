"""
For a map, how many squares can we count?

Input: List of strings -> each row is a row in the map, which is 2D
Output: integer (count of squares)
Rules:
- A map will only have two symbols, # or .
- A square is a p x p subset of the map for which *all* 4 corners have a # symbol
    - It doesn't matter what symbol the other encompasing chars have, as long as the 4 corners are #
- A square can be at minimum 2x2, meaning a single # can't count as a square
- There is no specified maximum, so the max height of a square is dictated by how large the input is
- Squares can be overlapping on the grid
    - Two squares can share the same corner or one square can be completely encapsulated within another

Data structures:
- Tuple -> To store coordinates - (row, col)
- Set -> Set of all (row, col) coordinates of each # in the map, for easy lookup as we iterate through
- Int -> Calculate max square len / width size for a given row or col of the # we are iterating over,
         based on how long or tall the map is
- Range -> iterate over all possible square sizes from 2 to max

High-level:
Find all (row, col) coordinates of each # and store in a set. For each # coordinate in the set, treat it as a top left coordinate.
Find the max square size based on the dimensions of the map. For each square size from 2 to the max, increment a count if a square
exists. Return the final count.

A:
- Iterate through the map to find all # coordinates. Store (row, col) idx values in a set -> `tree_coordinates`
- Init `count` to 0
- For each coordinate:
    - Based on its row and col idxs, figure out what the max square size could be that includes the coordinate as a top left corner
        - Min of (length of row - col) and (length of map - row)
    - For an `increment` in range from 1 to the max (exclusive):
        - Find what top right coordinates would be. Check if it exists in set. If not, continue
            - Top right = same row, col += `increment`
        - Find bottom left coordinate. If not in set, continue
            - Bottom left = row += `increment`, same col
        - Find bottom right coordinate. If not in set, continue
            - Bottom right = row += `increment`, col += `increment`
        - Increment `count` by 1 if we get to this point
- Return `count`

"""

TREE_SYMBOL = '#'

def get_tree_coordinates(map):
    coordinates = set()
    for idx_row in range(len(map)):
        for idx_col in range(len(map[idx_row])):
            if map[idx_row][idx_col] == TREE_SYMBOL:
                coordinates.add((idx_row, idx_col))
    return coordinates

def get_square_count(map):
    tree_coordinates = get_tree_coordinates(map)
    count = 0

    max_row_idx = len(map)
    max_col_idx = len(map[0])

    for (row, col) in tree_coordinates:
        max_square_size = min(max_col_idx - col, max_row_idx - row)
        for increment in range(1, max_square_size):
            top_right = (row, col + increment)
            if not top_right in tree_coordinates:
                continue

            bottom_left = (row + increment, col)
            if not bottom_left in tree_coordinates:
                continue

            bottom_right = (row + increment, col + increment)
            if not bottom_right in tree_coordinates:
                continue

            count += 1

    return count


# print(get_square_count(['.....', '.....', '.....', '.....', '.....']) == 0)
# print(get_square_count(['#...#', '.....', '.....', '.....', '#...#']) == 1)
# print(get_square_count(['.#..#', '.....', '.....', '.#..#', '.....']) == 1)
# print(get_square_count(['.....', '.....', '.##..', '.##..', '.....']) == 1)
# print(get_square_count(['#.###', '.##.#', '##.##', '.#.#.', '.##.#']) == 1)
# print(get_square_count(['#..#', '.##.', '.##.', '#..#']) == 2)
# print(get_square_count(['#...#', '.....', '..#.#', '.....', '#.#.#']) == 2)
# print(get_square_count(['#...#..', '.......', '..#...#', '.......', '#...#..', '.......', '..#...#']) == 2)
# print(get_square_count(['.##..', '.##.#', '.....', '#.##.', '..##.']) == 2)
# print(get_square_count(['#.#.#', '.....', '#.#.#', '.....', '#.#.#']) == 5)
# print(get_square_count(['#####', '#####', '#####', '#####', '#####']) == 30)


with open('day_3.txt', 'r') as file:
    map = file.readlines()
map = [row.strip() for row in map]

print(get_square_count(map))  # Part 1 complete!




"""
Rotated square means:
    - Top right coordinate:
        - New row = Where row would be without rotation + (rotation amount). For rotation of 1, this is old row + 1
        - New col = Where col would be without rotation - (rotation amount). For rotation of 1, this is old col - 1
    - Bottom right coordinate:
        - New row = Same as old
        - New col = Old col - (2 * rotation amount)
    - Bottom left coordinate:
        - New row = Old row - (rotation amount)
        - New col = Old col - (rotation amount)
Max number of rotations = Square size - 2 (or, alternatively, size increment - 1)
    - For a square of size 5, we can only rotate 3 times. If we rotate 4, the 4th rotation looks the same as original square

    Ex:

    0 rotations:
    ....#...#
    .........
    .........
    .........
    ....#...#

    1 rotation:
    ....#....
    .......#.
    .........
    ...#.....
    ......#..

    2 rotations:
    ....#....
    .........
    ..#...#..
    .........
    ....#....

    3 rotations:
    ....#....
    .#.......
    .........
    .....#...
    ..#......

    4 rotations (same as 0, would have been caught already):
    #...#...
    ........
    ........
    ........
    #...#...


Max square size = Even though this is inefficient, to keep things simple, I'm going max square size = len of map


High-level:
Find all (row, col) coordinates of each # and store in a set. For each # coordinate in the set, treat it as a top left coordinate.
Treat max square size as the length of the map for ease.
For each size increment from 1 to max square size, increment a count if a square exists at any rotation from 0 to
the size increment - 1 (inclusive).
If a corner's row or col coordinate would fall below 0 or higher than the max row or col, respectively, move on to the next coordinate.


Algorithm:
- Iterate through the map to find all # coordinates. Store (row, col) idx values in a set -> `tree_coordinates`
- Init `count` to 0
- For each coordinate:
    - Set `increment` to 1
    - Set boolean `issue_present` to False
    - For `increment` from 1 to len of map:
        - For `rotation` from 0 to `increment` (exclusive):
            - Find what top right coordinate would be.
                - Top right = same row + `rotation`, col += (`increment` - `rotation`)
                - If either new row or new col are < 0 or above max row or max col OR coordinate doesn't exist in set:
                    - Continue
            - Find bottom left coordinate.
                - Bottom left = row += (`increment` - `rotation`), same col - `rotation`
                - If either new row or new col are < 0 or above max row or max col OR coordinate doesn't exist in set:
                    - Continue
            - Find bottom right coordinate.
                - Bottom right = row += `increment`, col += (`increment` - 2 * `rotation`)
                - If either new row or new col are < 0 or above max row or max col OR coordinate doesn't exist in set:
                    - Continue
            - Increment `count` by 1 if we get to this point
- Return `count`

"""

def is_coordinate_valid(map, row, col):
    if row < 0 or col < 0:
        return False
    try:
        map[row][col]
        return True
    except IndexError:
        return False

def get_square_count(map):
    tree_coordinates = get_tree_coordinates(map)
    count = 0

    for (row, col) in tree_coordinates:
        for increment in range(1, len(map)):
            for rotation in range(0, increment):
                # print(f"{rotation=}")
                # print(f"{increment=}")

                # Top right coordinate
                new_row = row + rotation
                new_col = col + increment - rotation

                # print(f"Top right: {(new_row, new_col)}")

                top_right = (new_row, new_col)
                if not is_coordinate_valid(map, new_row, new_col) or not top_right in tree_coordinates:
                    continue

                # Bottom left coordinate
                new_row = row + increment - rotation
                new_col = col - rotation

                # print(f"Bottom left: {(new_row, new_col)}")

                bottom_left = (new_row, new_col)
                if not is_coordinate_valid(map, new_row, new_col) or not bottom_left in tree_coordinates:
                    continue

                # Bottom right coordinate
                new_row = row + increment
                new_col = col + increment - (2 * rotation)

                # print(f"Bottom right: {(new_row, new_col)}")

                bottom_right = (new_row, new_col)
                if not is_coordinate_valid(map, new_row, new_col) or not bottom_right in tree_coordinates:
                    continue

                count += 1

    return count



# print(get_square_count(['#...#', '.....', '.....', '.....', '#...#']) == 1)
# print(get_square_count(['.#...', '....#', '.....', '#....', '...#.']) == 1)
# print(get_square_count(['..#..', '.....', '#...#', '.....', '..#..']) == 1)
# print(get_square_count(['....#..', '.......', '#......', '.......', '......#', '.......', '..#....']) == 1)
# print(get_square_count(['#..#..#', '.......', '.......', '#..#..#', '.......', '.......', '#..#..#']) == 6)
# print(get_square_count(['..#....', '....#..', '.#....#', '...#...', '#....#.', '..#....', '....#..']) == 6)
# print(get_square_count(['#.###', '.##.#', '##.##', '.#.#.', '.##.#']) == 5)
# print(get_square_count(['#######', '#######', '#######', '#######', '#######', '#######', '#######']) == 196)


print(get_square_count(map))  # Part 2 complete!



# If I clean up the code above, because it is hideous.....
def get_square_count(map):
    tree_coordinates = get_tree_coordinates(map)
    count = 0

    for (row, col) in tree_coordinates:
        for increment in range(1, len(map)):
            for rotation in range(0, increment):

                # Top right, bottom left, bottom right coordinates
                rotated_coordinates = [
                    (row + rotation, col + increment - rotation),
                    (row + increment - rotation, col - rotation),
                    (row + increment, col + increment - (2 * rotation))
                ]

                if all(
                    is_coordinate_valid(map, *coord) and
                    coord in tree_coordinates for coord in rotated_coordinates
                ):
                    count += 1

    return count


print(get_square_count(map))

"""
How to make this more efficient, if I had time:
- Instead of using every single tree as a top left and checking for where top right would be, just use the trees
  in the map itself.
    - Pick two trees and compute the "vector" between them (row change, col change)
    - Rotate that by 90 degrees (this just reuses the math I already wrote)
    - Add that rotated vector to each of the trees to get the coordinates for the bottom left and bottom right
    - Check whether both are in the set
    - Only thing is that with this approach, we have to be careful with double counting. I didn't have that issue
      with my approach above
- We also didn't actually need bounds checks. Even if an index goes out of bounds or negative, its coordinates
  won't be in the set, which is really what we care about in the end

"""