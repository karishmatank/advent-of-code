"""
We'll first strip off any excess ? on the left and right sides of any real letters
If the remaining barcode string has 0 or 1 letters, then we know our answer ->  min instruction needed is 1
If the remaining string is longer than 2:
    It seems like a waste to try different patterns and see what works, that seems incredibly inefficient.
    I can't think of a clean shortcut however based on just the properties of the string to figure out what the min pattern size is
    So I'll try another way.

    Ex:
         o??v???y
    idx: 01234567

    Let's try pattern sizes.
    If we had a size of 1, we would need all indices to be the same letter or ?
        - While we would have already caught the all ? case, we may not catch a case where we have both repeating chars and ?
          such as 'g???g'
    If we had a size of 2, we would need indices 0, 2, 4, 6 to be the same letter or ?. Same with 1, 3, 5, 7
    However, the second check fails, as idx 3 has a 'v' and idx 7 has a 'y'
    If we had a size of 3, we would have 3 groups of indices- 0, 3, 6 + 1, 4, 7 + 2, 5
        - The first group fails as we have 'o' at 0 and 'v' at 3
    Let's try size of 4 next: index groups are 0, 4 + 1, 5 + 2, 6 + 3, 7
        - The 3, 7 group fails as 'v' is at 3 and 'y' is at 7
    Let's try size 5: index groups are 0, 5 + 1, 6 + 2, 7 + 3 + 4
        - This works, so the min size is 5.


Algorithm:
- Strip off excess '?' from the input string -> `cleaned`
- If length of unique chars in `cleaned` is 0 or 1, return 1
- For a pattern length `p` ranging from 1 to the length of `cleaned` (exclusive):
    - Create index groups
        - For each `i` from 0 to `p` exclusive, create a range from `i` to length of `cleaned` in increments of `p`
    - For each `i` per index group, create a set of chars at those idxs in `cleaned`. Only keep non '?' chars
    - If every index group set has a length of <= 1:
        - Return `p`
- If we get here, simply return the length of `cleaned` -> no smaller alternative available
"""

def find_min_pattern_len(barcode):
    cleaned = barcode.strip('?')
    if len(cleaned) <= 1:
        return 1
    for p in range(1, len(cleaned)):
        groups = [range(i, len(cleaned), p) for i in range(0, p)]
        group_chars = list(map(lambda r: set(cleaned[i] for i in r if cleaned[i] != '?'), groups))
        if all(len(chars) <= 1 for chars in group_chars):
            return p
    return len(cleaned)


# print(find_min_pattern_len('rgbrgbrgbr') == 3)
# print(find_min_pattern_len('?rv') == 2)
# print(find_min_pattern_len('o??v???y') == 5)
# print(find_min_pattern_len('??bg?v??') == 4)
# print(find_min_pattern_len('??b?????') == 1)
# print(find_min_pattern_len('???') == 1)

# print(find_min_pattern_len('g???g?') == 1)


with open('day_4.txt', 'r') as file:
    barcodes = file.readlines()
barcodes = [code.strip() for code in barcodes]

sum = 0
for code in barcodes:
    sum += find_min_pattern_len(code)
print(sum)  # Part 1 complete!





single_barcode = ''.join(barcodes)
print(find_min_pattern_len(single_barcode))  # Part 2 complete!