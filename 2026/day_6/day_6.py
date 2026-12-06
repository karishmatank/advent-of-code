import math

with open('day_6.txt', 'r') as file:
    connections_str = file.readlines()
connections_str = [c.strip() for c in connections_str]

# Represent the undirected graph as a dictionary
connections = {}
for c in connections_str:
    node1, nodes2 = c.split('-')
    nodes2 = nodes2.split(',')

    connections.setdefault(node1, set())
    connections[node1].update(nodes2)

    for node in nodes2:
        connections.setdefault(node, set())
        connections[node].add(node1)

# If we count nodes with a certain # of connections, what do we see?
grouped_by_conn_count = {}
for key, c_set in connections.items():
    c_count = len(c_set)
    grouped_by_conn_count.setdefault(c_count, set())
    grouped_by_conn_count[c_count].add(key)
# print(grouped_by_conn_count)

counts = {key: len(value) for key, value in grouped_by_conn_count.items()}
# print(counts)

"""
As expected, we see 4 notes with 2 connections, which represent our corners
We also see a number of nodes that have 3 connections, which represent the outer square edges
All other nodes have 4 connections.

So how do we figure out which node is directly in the middle?
- What if we try to "rip out" the edges and corners? We know which nodes they are- they have counts of 2 and 3
- If we "rip them out" of the graph, then we'll have a slightly smaller square of nodes remaining. That will
  create new edges and corners
- We repeat the entire process until we are left with one node, which is the middle one.

Algorithm:
- We've already created the master undirected graph from the input
- Create a set of nodes from the keys of the undirected graph -> `remaining`
- While length of `remaining` is > 1:
    - Create a `grouped_by_conn_count` dictionary that groups nodes together based on # of connections
        - Key: connection count
        - Value: set of node IDs with that number of connections
            - Node ID must be in `remaining`
            - Node ID connection count must be off of IDs in `remaining`
    - For each node ID that has 2 or 3 connections, remove that ID from `remaining`
- Return the id of the remaining ID in `remaining`
"""

remaining = set(connections.keys())

def create_conn_count_groups():
    groups = {}
    for id in remaining:
        c_count = len({c for c in connections[id] if c in remaining})
        groups.setdefault(c_count, set())
        groups[c_count].add(id)
    return groups

while len(remaining) > 1:
    new_groups = create_conn_count_groups()
    for node_id in new_groups[2].union(new_groups[3]):
        remaining.discard(node_id)
print(remaining)  # Part 1 complete!




"""
Node ID 1 true coordinates are (47, 30)
Node ID 2 true coordinates are (29, 59)
Node ID 3 true coordinates are (56, 35)

I got some hints to get to this part specifically -> We can create a "relative" coordinate system by selecting two corners
and calculating their distance to each of 1, 2, and 3.
- We should pick adjacent corners rather than opposite -> This helps to remove one direction as an unknown variable to
  make it easier to solve a system of equations
Ex:
.--.--.--.--.
|  |  |  |  |
.--.--.--X--.
|  |  |  |  |
.--.--.--.--.
|  |  |  |  |
.--.--.--.--.
|  |  |  |  |
.--.--.--.--.
Let's say top left coordinate is (0, 0) and bottom left coordinate is (0, 4)
We can figure out the coordinate of X via its shortest path to each corner:
- We move y spaces to the left to get to the left edge
- We move x1 spaces up to get to top left
- We move x2 spaces down to get to top right

x1 + y = 4 (to the top left)
x2 + y = 6 (to the top right)

We also know that x1 + x2 = 5 - 1 because this is a 5x5 grid, but remove 1 as we're counting graph edges
We have enough to solve this:
-> x1 + y = 4, (4 - x1) + y = 6 -> This resolves to y = 3, which means x1 = 1 and x2 = 3
So in our fake coordinate system, X's coordinates are (x1, y), or (1, 3)

What I added on my own:
- It looks like we have to use those fake coordinates on all of 1, 2, 3 to figure out what the right orientation of the map is
    - 2 clearly looks closest to the top right if I had to guess, but not sure it is wise to go off of just that
    - What we can do is grab every pair of adjacent corners and tabulate coordinates for 1, 2, and 3 off of those
    - The pair of coordinates that matches the shape of the actuals are the top and bottom left corners
        - Shape meaning x2 < x1 < x3 and y1 < y3 < y2
- Once we know the correct top and bottom left corners, we can find the true coordinates of those corners based on
  the true coordinates of 1, 2, and 3
- We can then find the shortest distance between ID 2026 and the top and bottom left corners to find its true coordinates

To find the shortest distance, we'll use a version of BFS.

Algorithm:

`get_shortest_length`
Input: graph, start ID, end ID
Output: int
Algorithm:
    - If start ID matches end ID, return 0
    - Initialize an set `next`, include the start ID
    - Initialize an set `seen`, include the start ID
    - Initialize a `count` to 0
    - Until we find the end ID:
        - Initialize empty set `connected`
        - For each ID in `next`:
            - Get the IDs that the ID is connected to from the graph -> add to `connected`
        - Increment count by 1
        - If the end ID is in `connected`, break
        - Reassign `next` to a new set of IDs in `connected` that are not in `seen`
        - Add all `connected` IDs to `seen`
    - Return `count`

`get_relative_id_coordinates`
Input: graph, id, top_left_id, bottom_left_id
Output: tuple of integers (coordinates)
Algorithm:
    - Calculate shortest path to `top_left_id` -> `get_shortest_length` (this is x1 + y)
    - Calculate shortest path to `bottom_left_id` -> `get_shortest_length` (this is x2 + y)
    - Calculate # of edges on outer graph side -> len of sqrt(total # of nodes in the graph) - 1 (this is x1 + x2)
    - y = (sum of shortest paths - # of edges on outer graph side) / 2
    - x1 = shortest path to `top_left_id` - y
    - Return (x1, y)

Main:
- Get the IDs for the 4 corners from our original graph
- For each combination of IDs (order matters), find those that have a shortest path len of sqrt(total # of nodes in the graph) - 1
    - (This represents one side of the square)
- For each corner pair:
    - Find relative coordinates of 1, 2, and 3 -> `get_relative_id_coordinates`
    - If x2 < x1 < x3 and y1 < y3 < y2:
        - break
- Calculate true top left coordinates
    - All of (fake x1 to real x1), (fake x2 to real x2), (fake x3 to real x3) should translate over by same factor
    - Same story for fake y1 vs real y1, etc.
- Calculate true bottom left coordinates
    - Same methodology as above
- Find coordinates of '2026' vs the true top left and true bottom left IDs -> `get_relative_id_coordinates`
- Answer is resulting x + true top left x, resulting y + true top left y

"""

REAL_COORDINATES_1 = (47, 30)
REAL_COORDINATES_2 = (29, 59)
REAL_COORDINATES_3 = (56, 35)

def get_shortest_length(graph, start_id, end_id):
    if start_id == end_id:
        return 0
    next = set([start_id])
    seen = set([start_id])
    count = 0

    while True:
        connected = set()
        for id in next:
            connected.update(graph[id])
        count += 1
        if end_id in connected:
            break
        next = set({i for i in connected if i not in seen})
        seen.update(connected)

    return count

def get_relative_id_coordinates(graph, id, top_left_id, bottom_left_id):
    top_left_path = get_shortest_length(graph, id, top_left_id)
    bottom_left_path = get_shortest_length(graph, id, bottom_left_id)
    side_edges = math.sqrt(len(graph.keys())) - 1
    y = (top_left_path + bottom_left_path - side_edges) / 2
    x1 = top_left_path - y
    return (x1, y)


corners = grouped_by_conn_count[2]
total_nodes = len(connections.keys())
side_edge_length = math.sqrt(total_nodes) - 1
corner_pairs = {(id1, id2) for id1 in corners
                           for id2 in corners
                           if get_shortest_length(connections, id1, id2) == side_edge_length}

for top_left_id, bottom_left_id in corner_pairs:
    x1, y1 = get_relative_id_coordinates(connections, '1', top_left_id, bottom_left_id)
    x2, y2 = get_relative_id_coordinates(connections, '2', top_left_id, bottom_left_id)
    x3, y3 = get_relative_id_coordinates(connections, '3', top_left_id, bottom_left_id)
    if x2 < x1 < x3 and y1 < y3 < y2:
        break

if (len(set([REAL_COORDINATES_1[0] - x1, REAL_COORDINATES_2[0] - x2, REAL_COORDINATES_3[0] - x3])) != 1 or
    len(set([REAL_COORDINATES_1[1] - y1, REAL_COORDINATES_2[1] - y2, REAL_COORDINATES_3[1] - y3])) != 1):
    print("Something went wrong...  can't complete translation")

translate_x = REAL_COORDINATES_1[0] - x1
translate_y = REAL_COORDINATES_1[1] - y1
top_left_coordinates = (translate_x, translate_y)
bottom_left_coordinates = (translate_x + side_edge_length, translate_y)

relative_coordinates_2026 = get_relative_id_coordinates(connections, '2026', top_left_id, bottom_left_id)
true_coordinates_2026 = (top_left_coordinates[0] + relative_coordinates_2026[0],
                         top_left_coordinates[1] + relative_coordinates_2026[1])
print(true_coordinates_2026)  # Day 2 complete!




# print(get_shortest_length(connections, '1674', '312'))
# print(get_shortest_length(connections, '1674', '1318'))
# print(get_shortest_length(connections, '1674', '1106'))
# print(get_shortest_length(connections, '1', '2'))