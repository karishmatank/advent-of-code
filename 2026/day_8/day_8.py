import math

def find_password(seed, password_start, password_length):
    extended = seed
    step = 1
    while len(extended) < (password_start + password_length):
        start_idx = step - 1
        end_idx = start_idx + step
        substr = extended[start_idx:end_idx]
        extended = extended + substr[::-1]
        step += 1

    password_idx_start = password_start - 1
    password_idx_end = password_idx_start + password_length
    return extended[password_idx_start:password_idx_end]


# seed = 'abcde'
# password_start = 60
# password_length = 8
# print(find_password(seed, password_start, password_length) == 'dceacbed')

with open('day_8.txt', 'r') as file:
    for line in file:
        if 'Seed' in line:
            seed = line.replace('Seed: ', '').strip()
        elif 'Password start' in line:
            password_start = int(line.replace('Password start: ', '').strip())
        elif 'Password length' in line:
            password_length = int(line.replace('Password length: ', '').strip())

print(find_password(seed, password_start, password_length))  # Part 1 complete!




"""
My initial thought was that it would be nice if we can provide a char number (or index alternatively) and identify
which letter is at that index. We'd have to do it without building the entire string as that obviously doesn't work
for larger inputs.

I couldn't quite find the right approach though, so I got a hint to figure out what step the letter came from
based on how long a string is after a given step N and keep repeating the process.

How long is a string after step N?
    Let's take the example in the problem statement:
    seed = 'abcde'

    step 0 = total chars in string is 5 letters (seed)
    step 1 = total chars in string is 5 + 1 = 6
    step 2 = 5 + (2 + 1) = 8
    step N = seed len + (N + N - 1 + N - 2 + ... + 1) => seed len + (N * (N + 1) / 2)

Let's say we're looking for char number 60.
    step 10 = total string is at 60 chars
    So we're looking for the last char in the extended string
    Since it came from step 10, that means that the step started from char 10 of the extended string (since it builds on itself)
    So which char in the string is the 10th?

    Step 3 = total string is at 11 chars
    So the 10th char was added during step 3
    Since the string is added while reversed:
        - The 11th char in the string is the same as the 3rd char
        - The 10th char in the string is the same as the 4th char
    So which char in the string is the 4th?

    4th char comes directly from the seed, since seed has len 5
    4th char = char at index 3 = "d"

Let's say we're looking for char number 61 now.
    step 10 = total string is at 60 chars, not enough
    step 11 = total string is at 71 chars

    (71 - 61) = 10
     ^    ^
     |    Char number we're looking for
     Total str len of smallest valid step number

    So we're looking for char 11 (smallest valid step number) + 10 = 21
    Where is char 21?

    step 5 = total string is 20 chars, not enough
    step 6 = total string is 26 chars

    (26 - 21) = 5
    So we're looking for char 6 (smallest valid step number) + 5 = 11
    Where is char 11?

    step 3 = total string is 11 chars
    (11 - 11) = 0
    So we're looking for char 3 + 0 = 3
    That's in the seed itself at index 3 - 1 = 2, which is "c"


Algorithm:

`find_smallest_valid_step`
Input: int (`char_num`), string (`seed`)
Output: int (step number)

seed len + (N * (N + 1) / 2) >= char_num
=> N^2 + N - 2 * (`char_num` - length of `seed`) >= 0

Steps:
- If `char_num` is <= len(`seed`)
    - Return 0
- Apply quadratic formula ->
    a = 1
    b = 1
    c = -2 * (`char_num` - length of `seed`)

    x = (-1 +/- sqrt(1^2 - 4*1*c)) / (2*1)
- Find positive x solution and round up to nearest integer
- Return that integer


`get_char`
Input: `char_num` (int), `seed` (str)
Output: string (single char)
Steps:
- Set `new_char_num` to `char_num`
- Until we get a `new_char_num` <= len(`seed`):
    - Find the smallest valid step number `step` that contains the char at `new_char_num` -> `find_smallest_valid_step`
    - Set `new_char_num` to length of seed + (`step` * (`step` + 1) / 2) - `new_char_num` + `step`
- Return the char in `seed` at index `new_char_num` - 1


Main:
- Create an empty string `password` (we'll build it incrementally)
- For a `char_num` starting from `password_start` and ending at `password_start` + `password_length` (exclusive):
    - Get the char at `char_num` -> `get_char`
    - Append char onto the end of `password`
- Return `password`

"""


def find_smallest_valid_step(char_num, seed):
    if char_num <= len(seed):
        return 0

    a = 1
    b = 1
    c = -2 * (char_num - len(seed))

    x = (-b + math.sqrt(b ** 2 - 4 * a * c)) / (2 * a)
    return math.ceil(x)

def get_char(char_num, seed):
    new_char_num = char_num
    while new_char_num > len(seed):
        step = find_smallest_valid_step(new_char_num, seed)
        new_char_num = int(len(seed) + (step * (step + 1) / 2) - new_char_num + step)
    return seed[new_char_num - 1]

def find_password_v2(seed, password_start, password_length):
    password = ''
    for char_num in range(password_start, password_start + password_length):
        password += get_char(char_num, seed)
    return password


password_start += 100000000000000
print(find_password_v2(seed, password_start, password_length))  # Part 2 complete





# print(find_smallest_valid_step(60, 'abcde') == 10)
# print(find_smallest_valid_step(61, 'abcde') == 11)
# print(find_smallest_valid_step(62, 'abcde') == 11)
# print(find_smallest_valid_step(3, 'abcde') == 0)
# print(find_smallest_valid_step(5, 'abcde') == 0)
# print(find_smallest_valid_step(6, 'abcde') == 1)