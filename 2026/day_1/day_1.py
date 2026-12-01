from functools import reduce

with open('day_1.txt', 'r') as file:
    ids = file.readlines()

ids = [id.strip() for id in ids]

# Calculate frequency of each id
def update_freq(freq, id):
    freq.setdefault(id, 0)
    freq[id] += 1
    return freq

freq = reduce(update_freq, ids, {})

# Sort based on frequency and get top 3
sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)
top_3 = sorted_freq[:3]
product = reduce(lambda acc, pair: acc * int(pair[0]), top_3, 1)
print(product)  # Part 1 complete!



bottom_3 = sorted_freq[-3:]
product = reduce(lambda acc, pair: acc * int(pair[0]), bottom_3, 1)
print(product)  # Part 2 complete!