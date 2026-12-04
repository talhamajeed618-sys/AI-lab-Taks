
import heapq
from collections import deque

# ==========================================
# LAB 05 - TASK 1: ATTACK PATH ANALYSIS
# ==========================================

# T1: Store all 35 moves from Appendix A
# Format: Start, Destination, Effort, Technique

moves = [
    ("Internet", "Web-Server", 8, "SQL injection"),
    ("Internet", "Mail-Server", 9, "Unpatched mail service"),
    ("Internet", "VPN-Gateway", 10, "Credential stuffing"),
    ("Internet", "Guest-WiFi", 4, "Weak WiFi password"),
    ("Internet", "Employee-Laptop", 6, "Phishing email"),
    ("Web-Server", "App-Server", 12, "Web shell and pivot"),
    ("Web-Server", "File-Server", 14, "Misconfigured share"),
    ("Mail-Server", "Employee-Laptop", 3, "Malicious attachment"),
    ("Mail-Server", "HR-Workstation", 4, "Targeted phishing"),
    ("VPN-Gateway", "Employee-Laptop", 2, "Valid VPN session"),
    ("VPN-Gateway", "Jump-Server", 12, "Reused admin password"),
    ("Guest-WiFi", "Employee-Laptop", 7, "ARP spoofing"),
    ("Guest-WiFi", "Dev-Workstation", 9, "Flat network, no VLAN"),
    ("Employee-Laptop", "HR-Workstation", 5, "SMB relay"),
    ("Employee-Laptop", "File-Server", 6, "Weak share password"),
    ("Employee-Laptop", "Dev-Workstation", 4, "RDP with reused password"),
    ("HR-Workstation", "File-Server", 5, "Saved credentials"),
    ("HR-Workstation", "Finance-Server", 11, "Stolen finance login"),
    ("Dev-Workstation", "Build-Server", 4, "Stolen SSH key"),
    ("Dev-Workstation", "App-Server", 6, "Hard-coded credentials in code"),
    ("File-Server", "Backup-Server", 7, "Backup password in a file"),
    ("File-Server", "Admin-Workstation", 10, "Credential dump"),
    ("App-Server", "Database-Server", 9, "Default database password"),
    ("Build-Server", "App-Server", 3, "Deployment keys"),
    ("Build-Server", "Domain-Controller", 13, "Build account has domain rights"),
    ("Backup-Server", "Domain-Controller", 8, "Copy of AD database"),
    ("Backup-Server", "Database-Server", 7, "Unencrypted database backup"),
    ("Admin-Workstation", "Jump-Server", 3, "Saved RDP session"),
    ("Admin-Workstation", "Domain-Controller", 7, "Pass-the-hash"),
    ("Jump-Server", "Domain-Controller", 4, "Admin login"),
    ("Jump-Server", "Database-Server", 5, "Admin access"),
    ("Jump-Server", "Log-Server", 6, "Admin access to SIEM"),
    ("Domain-Controller", "Database-Server", 2, "Domain admin rights"),
    ("Domain-Controller", "Log-Server", 3, "Disable logging"),
    ("Finance-Server", "Database-Server", 8, "Reporting database link")
]


# Build a directed graph
def build_graph(move_list):
    graph = {}

    for start, end, cost, technique in move_list:
        if start not in graph:
            graph[start] = []

        if end not in graph:
            graph[end] = []

        graph[start].append((end, cost))

    return graph


graph = build_graph(moves)

print("=" * 50)
print("T1: GRAPH INFORMATION")
print("=" * 50)
print("Total systems:", len(graph))
print("Total moves:", len(moves))


# Find a path using parent information
def get_path(start, target, parent):
    if start == target:
        return [start]

    if target not in parent:
        return None

    path = []
    current = target

    while current != start:
        path.append(current)
        current = parent[current]

    path.append(start)
    path.reverse()

    return path


# T2: Dijkstra algorithm
def dijkstra(graph, start):
    distance = {}

    for system in graph:
        distance[system] = float("inf")

    parent = {}
    distance[start] = 0

    # Counter preserves insertion order when costs are equal
    counter = 0
    queue = [(0, counter, start)]

    settled = []
    trace = []

    while queue:
        current_cost, order, current = heapq.heappop(queue)

        # Ignore an outdated queue entry
        if current_cost != distance[current]:
            continue

        settled.append((current, current_cost))
        updated = []

        # Check every outgoing connection
        for neighbour, cost in graph[current]:
            new_cost = current_cost + cost

            if new_cost < distance[neighbour]:
                distance[neighbour] = new_cost
                parent[neighbour] = current

                counter += 1
                heapq.heappush(
                    queue, (new_cost, counter, neighbour)
                )

                updated.append((neighbour, new_cost))

        trace.append((current, current_cost, updated))

    return distance, parent, settled, trace


# Print the path and total effort
def print_path_result(start, target, distance, parent):
    path = get_path(start, target, parent)

    if path is None:
        print("Path: Unreachable")
        return

    print("Path:", " -> ".join(path))
    print("Total effort:", distance[target], "hours")
    print("Number of steps:", len(path) - 1)


# Run Dijkstra from Internet
distance, parent, settled, trace = dijkstra(
    graph, "Internet"
)


# T2: Print all systems sorted by minimum effort
print("\n" + "=" * 50)
print("T2: MINIMUM EFFORT FROM INTERNET")
print("=" * 50)

for system in sorted(graph, key=lambda x: distance[x]):
    print("\nSystem:", system)

    if distance[system] == float("inf"):
        print("Minimum effort: Unreachable")
    else:
        print("Minimum effort:", distance[system], "hours")
        path = get_path("Internet", system, parent)
        print("Path:", " -> ".join(path))


# T3: Important targets and techniques
print("\n" + "=" * 50)
print("T3: IMPORTANT TARGETS")
print("=" * 50)

targets = [
    "Database-Server",
    "Domain-Controller",
    "Log-Server"
]

for target in targets:
    print("\nTarget:", target)

    print_path_result(
        "Internet", target, distance, parent
    )

    path = get_path("Internet", target, parent)

    if path is not None:
        print("Techniques used:")

        for i in range(len(path) - 1):
            start = path[i]
            end = path[i + 1]

            for u, v, cost, technique in moves:
                if u == start and v == end:
                    print(
                        start, "->", end,
                        "| Effort:", cost,
                        "| Technique:", technique
                    )


# T4: Trace the first six settled systems
print("\n" + "=" * 50)
print("T4: FIRST SIX DIJKSTRA STEPS")
print("=" * 50)

for number, item in enumerate(trace[:6], start=1):
    system, cost, updated = item

    print("\nStep:", number)
    print("Settled system:", system)
    print("Effort so far:", cost)

    if updated:
        print("Distances updated:")

        for neighbour, new_cost in updated:
            print(neighbour, "=", new_cost)
    else:
        print("Distances updated: None")


# T5: Start Dijkstra from Database-Server
print("\n" + "=" * 50)
print("T5: START FROM DATABASE-SERVER")
print("=" * 50)

db_distance, db_parent, db_settled, db_trace = dijkstra(
    graph, "Database-Server"
)

for system in graph:
    print(system, "=", db_distance[system])


# BFS: Find a path with the fewest edges
def bfs(graph, start, target):
    queue = deque([[start]])
    visited = [start]

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == target:
            return path

        for neighbour, cost in graph[current]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(path + [neighbour])

    return None


# T6: Compare BFS and Dijkstra
print("\n" + "=" * 50)
print("T6: BFS VS DIJKSTRA")
print("=" * 50)

bfs_path = bfs(graph, "Internet", "Database-Server")

print("\nBFS path:")

if bfs_path is None:
    print("Unreachable")
else:
    print(" -> ".join(bfs_path))
    print("Number of steps:", len(bfs_path) - 1)

    # Calculate the effort of the BFS path
    bfs_effort = 0

    for i in range(len(bfs_path) - 1):
        start = bfs_path[i]
        end = bfs_path[i + 1]

        for neighbour, cost in graph[start]:
            if neighbour == end:
                bfs_effort += cost
                break

    print("Total BFS effort:", bfs_effort, "hours")

print("\nDijkstra path:")
print_path_result(
    "Internet", "Database-Server", distance, parent
)


# T7: Reverse every move and test again
print("\n" + "=" * 50)
print("T7: REVERSE GRAPH EXPERIMENT")
print("=" * 50)

reverse_moves = []

for start, end, cost, technique in moves:
    reverse_moves.append((end, start, cost, technique))

reverse_graph = build_graph(reverse_moves)

reverse_distance, reverse_parent, _, _ = dijkstra(
    reverse_graph, "Internet"
)

print("Reversed graph: Internet to Database-Server")

print_path_result(
    "Internet",
    "Database-Server",
    reverse_distance,
    reverse_parent
)


# T8: Remove the highest-effort edge from each
# cheapest path until Database-Server is unreachable
print("\n" + "=" * 50)
print("T8: HARDENING SIMULATION")
print("=" * 50)

remaining_moves = moves.copy()
round_number = 1

while True:
    current_graph = build_graph(remaining_moves)

    current_distance, current_parent, _, _ = dijkstra(
        current_graph, "Internet"
    )

    if current_distance["Database-Server"] == float("inf"):
        print("\nDatabase-Server is now unreachable.")
        break

    path = get_path(
        "Internet", "Database-Server", current_parent
    )

    print("\nRound:", round_number)
    print("Cheapest path:", " -> ".join(path))
    print(
        "Effort:",
        current_distance["Database-Server"],
        "hours"
    )

    # Find edges on the current path
    path_edges = []

    for i in range(len(path) - 1):
        start = path[i]
        end = path[i + 1]

        for move in remaining_moves:
            if move[0] == start and move[1] == end:
                path_edges.append(move)
                break

    # Pick the highest effort edge.
    # If tied, path order picks the edge nearer Internet.
    edge_to_remove = path_edges[0]

    for move in path_edges:
        if move[2] > edge_to_remove[2]:
            edge_to_remove = move

    print(
        "Move removed:",
        edge_to_remove[0], "->", edge_to_remove[1]
    )
    print("Removed effort:", edge_to_remove[2])

    remaining_moves.remove(edge_to_remove)
    round_number += 1


# T9: Remove each eligible system one at a time
print("\n" + "=" * 50)
print("T9: ISOLATION TEST")
print("=" * 50)

results = []

for removed_system in graph:
    if removed_system in ("Internet", "Database-Server"):
        continue

    # Remove every move entering or leaving the system
    new_moves = []

    for move in moves:
        if move[0] != removed_system and move[1] != removed_system:
            new_moves.append(move)

    new_graph = build_graph(new_moves)

    new_distance, new_parent, _, _ = dijkstra(
        new_graph, "Internet"
    )

    effort = new_distance["Database-Server"]

    # Count systems unreachable from Internet
    unreachable = 0

    for system in graph:
        if system == removed_system:
            unreachable += 1
        elif system not in new_distance:
            unreachable += 1
        elif new_distance[system] == float("inf"):
            unreachable += 1

    results.append(
        (removed_system, effort, unreachable)
    )


# Show reachable results first, sorted by effort
results.sort(
    key=lambda item: (
        item[1] == float("inf"),
        item[1],
        item[0]
    )
)

print("Removed system | Database effort | Unreachable systems")

for system, effort, unreachable in results:
    if effort == float("inf"):
        effort_text = "Unreachable"
    else:
        effort_text = str(effort) + " hours"

    print(
        system, "|",
        effort_text, "|",
        unreachable
    )


# T10: Remove all incoming moves to Database-Server
print("\n" + "=" * 50)
print("T10: BLOCK DATABASE INCOMING MOVES")
print("=" * 50)

incoming_moves = []

for move in moves:
    if move[1] == "Database-Server":
        incoming_moves.append(move)

print(
    "Incoming moves:",
    len(incoming_moves)
)

for move in incoming_moves:
    print(move[0], "->", move[1], "| Effort:", move[2])

# Remove all moves whose destination is Database-Server
protected_moves = []

for move in moves:
    if move[1] != "Database-Server":
        protected_moves.append(move)

protected_graph = build_graph(protected_moves)

protected_distance, protected_parent, _, _ = dijkstra(
    protected_graph, "Internet"
)

print("\nResult after removing incoming moves:")

print_path_result(
    "Internet",
    "Database-Server",
    protected_distance,
    protected_parent
)


# T11: Theory answers
print("\n" + "=" * 50)
print("T11: THEORY")
print("=" * 50)

print("\n(a) Why is the graph directed?")
print(
    "Attack moves work in a specific direction. "
    "A reverse move is not automatically possible."
)

print("\n(b) Why must Dijkstra use non-negative weights?")
print(
    "Negative weights can make a previously settled "
    "path cheaper and break Dijkstra's guarantee."
)

print("\n(c) How can effort values be estimated?")
print(
    "A security team can use penetration-test results, "
    "past incidents, required skills and controlled tests."
)

print("\nEND OF TASK 1")
