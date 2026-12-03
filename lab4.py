
from collections import deque

# Network of 30 devices
network = {
    "N01": ["N02"],
    "N02": ["N01", "N03", "N04", "N30"],
    "N03": ["N02", "N04", "N05", "N06", "N07", "N12", "N13"],
    "N04": ["N02", "N03", "N08", "N09", "N10", "N11", "N14", "N15"],
    "N05": ["N03"],
    "N06": ["N03"],
    "N07": ["N03"],
    "N08": ["N04", "N09", "N18", "N23"],
    "N09": ["N04", "N08"],
    "N10": ["N04", "N11", "N17"],
    "N11": ["N04", "N10"],
    "N12": ["N03", "N16", "N17"],
    "N13": ["N03", "N18", "N19", "N20"],
    "N14": ["N04", "N21", "N22", "N23"],
    "N15": ["N04", "N24", "N25", "N26", "N27"],
    "N16": ["N12"],
    "N17": ["N10", "N12"],
    "N18": ["N08", "N13"],
    "N19": ["N13"],
    "N20": ["N13"],
    "N21": ["N14"],
    "N22": ["N14"],
    "N23": ["N08", "N14"],
    "N24": ["N15"],
    "N25": ["N15"],
    "N26": ["N15"],
    "N27": ["N15", "N28", "N29"],
    "N28": ["N27"],
    "N29": ["N27"],
    "N30": ["N02"]
}


# BFS function
def bfs(network, start):
    queue = deque([start])
    visited = [start]
    order = []
    distance = {start: 0}
    parent = {start: None}

    while queue:
        current = queue.popleft()
        order.append(current)

        for neighbour in network[current]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

                distance[neighbour] = distance[current] + 1
                parent[neighbour] = current

    return order, distance, parent


# Part A - Q1
start = "N28"

order, distance, parent = bfs(network, start)

print("\nQ1: BFS Visit Order")
print(order)


# Part A - Q2
print("\nQ2: Hop Levels")

for hop in range(7):
    count = 0
    print("Hop", hop, end=": ")

    for device in order:
        if distance[device] == hop:
            print(device, end=" ")
            count = count + 1

    print(" Count =", count)


# Part A - Q3
print("\nQ3: Devices Infected Within Hours")

for hours in [2, 3, 4]:
    print("\nWithin", hours, "hours:")

    for device in order:
        if distance[device] <= hours:
            print(device, end=" ")

    print()


# Part A - Q4
print("\nQ4: Database Server")

print("Database Server N08 reached after",
      distance["N08"], "hours.")

last_hour = max(distance.values())

print("Last hour:", last_hour)
print("Last devices:")

for device in order:
    if distance[device] == last_hour:
        print(device)


# Part B - Q5
print("\nQ5: BFS Shortest Paths")

for target in ["N08", "N16"]:
    path = []
    current = target

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    print("\nTarget:", target)
    print("Path:", path)
    print("Hops:", len(path) - 1)


# Part B - Q6
print("\nQ6: DFS Path")

def dfs(network, start, goal):
    stack = [(start, [start])]
    visited = []

    while stack:
        current, path = stack.pop()

        if current not in visited:
            visited.append(current)

            if current == goal:
                return path

            for neighbour in reversed(network[current]):
                if neighbour not in visited:
                    new_path = path + [neighbour]
                    stack.append((neighbour, new_path))

    return []


path = dfs(network, "N28", "N08")

print("DFS Path:", path)
print("DFS Hops:", len(path) - 1)
print("BFS Hops:", distance["N08"])
print("DFS does not always find the shortest path.")


# Part C - Q7
print("\nQ7: Farthest Devices from N01")

order, distance, parent = bfs(network, "N01")

farthest_hour = max(distance.values())

print("Farthest hop:", farthest_hour)
print("Farthest devices:")

for device in order:
    if distance[device] == farthest_hour:
        print(device)


# Part C - Q8
print("\nQ8: Remove One Device")

for removed in ["N04", "N03", "N02"]:
    queue = deque(["N01"])
    visited = ["N01"]

    while queue:
        current = queue.popleft()

        for neighbour in network[current]:
            if neighbour != removed and neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

    unreachable = []

    for device in network:
        if device not in visited:
            unreachable.append(device)

    print("\nRemoved device:", removed)
    print("Unreachable devices:", unreachable)
    print("Count:", len(unreachable))


# Part C - Q9
print("\nQ9: Device to Isolate")

print("Recommended device: N27 (WiFi-AP)")
print("N28 connects to the network through N27.")
print("Isolating N27 early can block the guest laptop's route.")
