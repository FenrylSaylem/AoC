import time

start_time = time.perf_counter()

with open("input.txt", encoding="utf-8") as input_file:
    lines = input_file.read().splitlines()

start_room = "T"
levels = 9

recursive_layout = {}
mundane_layout = {}
room_name = None
rows = []
for line in lines + ['Room "":']:
    if line.startswith("Room"):
        if room_name is not None:
            half = len(rows) // 2
            recursive_layout[room_name] = rows[:half]
            mundane_layout[room_name] = rows[half:]
        room_name = line.split('"')[1]
        rows = []
    elif line.strip():
        rows.append(line.strip())
room_size = len(recursive_layout[start_room])

open_cell = {(side, 0): {(other_side, 0): 0 for other_side in range(4) if other_side != side} for side in range(4)}
wall = {}


def shortest_paths(graph, source):
    distance = {source: 0}
    queue = [source]
    queued = {source}
    for node in queue:
        queued.discard(node)
        for next_node, cost in graph[node]:
            if next_node in graph and distance[node] + cost < distance.get(next_node, distance[node] + cost + 1):
                distance[next_node] = distance[node] + cost
                if next_node not in queued:
                    queued.add(next_node)
                    queue.append(next_node)
    return distance


def combine(children, child_size, start_side=None):
    last_index = room_size - 1
    graph = {}
    for row in range(room_size):
        for column in range(room_size):
            for (side, position), links in children[row][column].items():
                edges = []
                for (other_side, other_position), cost in links.items():
                    edges.append(((row, column, other_side, other_position), cost))
                if side == 0 and row > 0:
                    edges.append(((row - 1, column, 2, position), 1))
                if side == 1 and column < last_index:
                    edges.append(((row, column + 1, 3, position), 1))
                if side == 2 and row < last_index:
                    edges.append(((row + 1, column, 0, position), 1))
                if side == 3 and column > 0:
                    edges.append(((row, column - 1, 1, position), 1))
                graph[(row, column, side, position)] = edges

    outer_ports = {}
    for row, column, side, position in graph:
        node = (row, column, side, position)
        if side == 0 and row == 0:
            outer_ports[node] = (0, column * child_size + position)
        if side == 1 and column == last_index:
            outer_ports[node] = (1, row * child_size + position)
        if side == 2 and row == last_index:
            outer_ports[node] = (2, column * child_size + position)
        if side == 3 and column == 0:
            outer_ports[node] = (3, row * child_size + position)

    block = {}
    for node, port in outer_ports.items():
        if start_side is None or port[0] == start_side:
            distance = shortest_paths(graph, node)
            links = {}
            for other_node, cost in distance.items():
                if other_node in outer_ports and other_node != node:
                    links[outer_ports[other_node]] = cost
            if links:
                block[port] = links
    return block


blocks = {}
for room_name in mundane_layout:
    cells = [[open_cell if tile == "." else wall for tile in row] for row in mundane_layout[room_name]]
    blocks[(room_name, 0)] = combine(cells, 1)

for level in range(1, levels):
    for room_name in recursive_layout:
        children = [[blocks[(child, level - 1)] for child in row] for row in recursive_layout[room_name]]
        blocks[(room_name, level)] = combine(children, room_size ** level)

children = [[blocks[(child, levels - 1)] for child in row] for row in recursive_layout[start_room]]
top_block = combine(children, room_size ** levels, start_side=3)

shortest_crossing = None
for links in top_block.values():
    for (side, position), cost in links.items():
        if side == 1 and (shortest_crossing is None or cost < shortest_crossing):
            shortest_crossing = cost
print("Part 1:", shortest_crossing)
print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
