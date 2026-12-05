import math

"""
First number is always 0, as we are starting with 0 and have the option to press 0 buttons

Brute force method could be to just try every distinct combination of 3 (with repeats) and record each number into a set.
Then add up each number in the set to get the answer.
"""

def press_buttons(*ops):
    current_value = 0
    for op in ops:
        if '*' in op:
            current_value *= int(op.strip('*'))
        elif '/' in op:
            current_value = math.floor(current_value / int(op.strip('/')))
        elif '->' in op:
            before, after = op.split('->')
            current_value = int(str(current_value).replace(before, after))
        elif op == 'oct':
            current_value = int(format(current_value, 'o'))
        elif op == 'bksp':
            current_value = int(str(current_value)[:-1] or 0)
        else:
            current_value = int(str(current_value) + op)
    return current_value


# practice_ops = '[9] [*9] [/2] [1->9] [oct] [bksp]'
# practice_ops = [op.strip('[]') for op in practice_ops.split()]

with open('day_5.txt', 'r') as file:
    ops = file.readline()
ops = [op.strip('[]') for op in ops.split()]

results = set()

for op1 in ops:
    results.add(press_buttons(op1))

    for op2 in ops:
        results.add(press_buttons(op1, op2))

        for op3 in ops:
            results.add(press_buttons(op1, op2, op3))

print(sum(results))  # Part 1 complete!




"""
It seems like a lost cause to try to find every combination of every button press like I did above, as we're not limited to 3.

Maybe it makes sense to think about this as a "path" from one value to another, where we move between both via a single button press.
If we start at 0, a single button press can get us to a specific set of values. From those values, we can get to other values
via another button press, etc.

We'll continue to keep track of all distinct values in a set (with the added restriction that they have to have 4 digits or less).
If we traverse our "paths" and find a value that we've already tracked in our set (meaning, we've seen it before and tried to find
all results of calling a single op on that value), we don't need to continue down that path anymore.

Within a given iteration, we can keep track of all "paths" in a separate set. We carry that set forward to the next iteration
as a starting point off of which we apply each button press.

Algorithm:
`press_button` -> Input is starting_value + op, output is transformed value
- Same process as above but if new value has 4+ digits, then just return the original

Main:
- Create an empty set `seen` with a single value of 0
- Create a set `starts` with a single value of 0
- While `starts` has 1+ members:
    - Create an empty set `results`
    - For each value in `starts` -> `start`:
        - For each operator:
            - Find the result of applying the operator to `start` -> `press_button`
              (take the function `press_buttons` and change it to allow for a starting value and single operator)
            - Add result to `results`
    - Create new set with all values in `results` that are not in `seen`. Reassign `starts` to that new set
    - Add all values in `results` to `seen`
- Sum up all values in `seen`
"""

# practice_ops = '[9] [*9] [/2] [1->9] [oct] [bksp]'
# practice_ops = [op.strip('[]') for op in practice_ops.split()]
# ops = practice_ops

def press_button(starting_value, op):
    new_value = starting_value
    if '*' in op:
        new_value *= int(op.strip('*'))
    elif '/' in op:
        new_value = math.floor(starting_value / int(op.strip('/')))
    elif '->' in op:
        before, after = op.split('->')
        new_value = int(str(starting_value).replace(before, after))
    elif op == 'oct':
        new_value = int(format(starting_value, 'o'))
    elif op == 'bksp':
        new_value = int(str(starting_value)[:-1] or 0)
    else:
        new_value = int(str(starting_value) + op)

    return new_value if new_value < 10000 else starting_value


seen = set([0])
starts = set([0])

while len(starts) > 0:
    results = set()
    for start in starts:
        for op in ops:
            results.add(press_button(start, op))

    starts = results - seen # What is in results that is not in seen
    seen.update(results)

print(sum(seen))  # Part 2 complete!