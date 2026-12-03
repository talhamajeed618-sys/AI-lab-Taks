
# =====================================================
# TASK A: GREEDY COIN CHANGE (GREEDY WORKS)
# =====================================================

def greedy_coins(coins, amount):

    coins = sorted(coins, reverse=True)

    selected_coins = []
    remaining = amount

    for coin in coins:

        while coin <= remaining:

            selected_coins.append(coin)
            remaining = remaining - coin

    return selected_coins


print("\n========== TASK A ==========")

amounts = [68, 41, 99]

for amount in amounts:

    answer = greedy_coins([25, 10, 5, 1], amount)

    print("Amount:", amount)
    print("Coins:", answer)
    print("Count:", len(answer))
    print("----------------------")


# =====================================================
# TASK B: GREEDY COIN CHANGE (GREEDY FAILS)
# =====================================================

print("\n========== TASK B ==========")

# Example 1
coins1 = [4, 3, 1]
amount1 = 6

answer1 = greedy_coins(coins1, amount1)
best1 = [3, 3]

print("Coins:", coins1)
print("Amount:", amount1)
print("Greedy Answer:", answer1)
print("Greedy Count:", len(answer1))
print("Best Answer:", best1)
print("Best Count:", len(best1))
print("----------------------")


# Example 2
coins2 = [9, 6, 5, 1]
amount2 = 11

answer2 = greedy_coins(coins2, amount2)
best2 = [6, 5]

print("Coins:", coins2)
print("Amount:", amount2)
print("Greedy Answer:", answer2)
print("Greedy Count:", len(answer2))
print("Best Answer:", best2)
print("Best Count:", len(best2))


# =====================================================
# TASK C: ACTIVITY SELECTION
# =====================================================

print("\n========== TASK C ==========")

activities = [
    ("A", 1, 4),
    ("B", 3, 5),
    ("C", 0, 6),
    ("D", 5, 7),
    ("E", 3, 9),
    ("F", 5, 9),
    ("G", 6, 10),
    ("H", 8, 11),
    ("I", 8, 12),
    ("J", 2, 14),
    ("K", 12, 16)
]


def activity_selection(activities, rule):

    if rule == "end":

        sorted_activities = sorted(
            activities,
            key=lambda x: x[2]
        )

    elif rule == "start":

        sorted_activities = sorted(
            activities,
            key=lambda x: x[1]
        )

    elif rule == "duration":

        sorted_activities = sorted(
            activities,
            key=lambda x: x[2] - x[1]
        )

    selected = []
    last_end = 0

    for activity in sorted_activities:

        name = activity[0]
        start = activity[1]
        end = activity[2]

        if start >= last_end:

            selected.append(activity)
            last_end = end

    return selected


# Run three rules
rules = ["end", "start", "duration"]

for rule in rules:

    result = activity_selection(activities, rule)

    print("Rule:", rule)
    print("Selected Activities:", result)
    print("Total Activities:", len(result))
    print("----------------------")


# =====================================================
# TASK D: GREEDY AND A* ON A MAP
# =====================================================

print("\n========== TASK D ==========")


# Map: S = Start, E = End, # = Wall, . = Empty
grid = [
    "..........",
    "...#......",
    "...#......",
    "...#####..",
    ".S.#...#E.",
    "...#...#..",
    ".......##.",
    "..####.##.",
    ".......##.",
    ".........."
]


# Find Start or End
def find(grid, letter):

    for r in range(len(grid)):

        for c in range(len(grid[r])):

            if grid[r][c] == letter:

                return (r, c)

    return None


# Manhattan Distance
def distance(cell, goal):

    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])


# Find Neighbours
def neighbors(grid, cell):

    r, c = cell

    result = []

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for dr, dc in directions:

        nr = r + dr
        nc = c + dc

        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):

            if grid[nr][nc] != "#":

                result.append((nr, nc))

    return result


# Greedy Best-First Search
def greedy(grid):

    start = find(grid, "S")
    goal = find(grid, "E")

    if start is None or goal is None:
        return [], []

    frontier = [start]

    came_from = {start: None}

    visited = []

    while len(frontier) > 0:

        best = frontier[0]

        for cell in frontier:

            if distance(cell, goal) < distance(best, goal):

                best = cell

        frontier.remove(best)

        visited.append(best)

        if best == goal:

            break

        for nxt in neighbors(grid, best):

            if nxt not in came_from:

                came_from[nxt] = best

                frontier.append(nxt)

    if goal not in came_from:

        return visited, []

    path = []

    cell = goal

    while cell is not None:

        path.append(cell)

        cell = came_from[cell]

    path.reverse()

    return visited, path


# A* Search
def a_star(grid):

    start = find(grid, "S")
    goal = find(grid, "E")

    if start is None or goal is None:
        return [], []

    frontier = [start]

    came_from = {start: None}

    cost = {start: 0}

    visited = []

    while len(frontier) > 0:

        best = frontier[0]

        # Choose smallest g + h
        for cell in frontier:

            if cost[cell] + distance(cell, goal) < cost[best] + distance(best, goal):

                best = cell

        frontier.remove(best)

        visited.append(best)

        if best == goal:

            break

        for nxt in neighbors(grid, best):

            new_cost = cost[best] + 1

            if nxt not in cost or new_cost < cost[nxt]:

                cost[nxt] = new_cost

                came_from[nxt] = best

                if nxt not in frontier:

                    frontier.append(nxt)

    if goal not in came_from:

        return visited, []

    path = []

    cell = goal

    while cell is not None:

        path.append(cell)

        cell = came_from[cell]

    path.reverse()

    return visited, path


# Display Map
def show(grid, visited, path):

    for r in range(len(grid)):

        line = ""

        for c in range(len(grid[r])):

            ch = grid[r][c]

            if ch == ".":

                if (r, c) in path:

                    ch = "*"

                elif (r, c) in visited:

                    ch = "o"

            line = line + ch

        print(line)


# Run Greedy
print("\nGREEDY SEARCH")

visited, path = greedy(grid)

if len(path) == 0:

    print("No path found")

else:

    show(grid, visited, path)

    print("Visited cells:", len(visited))

    print("Path length:", len(path) - 1)


# Run A*
print("\nA* SEARCH")

visited, path = a_star(grid)

if len(path) == 0:

    print("No path found")

else:

    show(grid, visited, path)

    print("Visited cells:", len(visited))

    print("Path length:", len(path) - 1)


# =====================================================
# TASK E: TESTING
# =====================================================

print("\n========== TASK E ==========")


# TEST 7: OPEN MAP WITHOUT WALLS
open_map = [
    "S......E"
]

print("\nTEST 7 - OPEN MAP")

print("Greedy:")
visited, path = greedy(open_map)

if len(path) == 0:
    print("No path found")
else:
    show(open_map, visited, path)
    print("Visited cells:", len(visited))
    print("Path length:", len(path) - 1)


print("\nA*:")
visited, path = a_star(open_map)

if len(path) == 0:
    print("No path found")
else:
    show(open_map, visited, path)
    print("Visited cells:", len(visited))
    print("Path length:", len(path) - 1)


# TEST 8: ORIGINAL LAB MAP
print("\nTEST 8 - ORIGINAL LAB MAP")

print("Greedy:")
visited, path = greedy(grid)

if len(path) == 0:
    print("No path found")
else:
    show(grid, visited, path)
    print("Visited cells:", len(visited))
    print("Path length:", len(path) - 1)


print("\nA*:")
visited, path = a_star(grid)

if len(path) == 0:
    print("No path found")
else:
    show(grid, visited, path)
    print("Visited cells:", len(visited))
    print("Path length:", len(path) - 1)


# TEST 9: OUR OWN MAP WITH WALLS
my_map = [
    "S.......",
    ".##.....",
    "...#....",
    "....##..",
    ".......E"
]

print("\nTEST 9 - MY OWN MAP")

print("Greedy:")
visited, path = greedy(my_map)

if len(path) == 0:
    print("No path found")
else:
    show(my_map, visited, path)
    print("Visited cells:", len(visited))
    print("Path length:", len(path) - 1)


print("\nA*:")
visited, path = a_star(my_map)

if len(path) == 0:
    print("No path found")
else:
    show(my_map, visited, path)
    print("Visited cells:", len(visited))
    print("Path length:", len(path) - 1)
