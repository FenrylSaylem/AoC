import time

start_time = time.perf_counter()

with open("input.txt", encoding="utf-8") as input_file:
    regions = input_file.read().strip().split("\n\n")


def next_states(robots, part, free_cells, offsets):
    states = []
    if part == 1:
        for position in robots:
            for offset in offsets:
                target = position + offset
                if target in free_cells and target not in robots:
                    states.append(robots - {position} | {target})
    else:
        for offset in offsets:
            moved_robots = set()
            for position in robots:
                cell_ahead = position + offset
                while cell_ahead in robots:
                    cell_ahead += offset
                if cell_ahead in free_cells:
                    moved_robots.add(position + offset)
                else:
                    moved_robots.add(position)
            states.append(frozenset(moved_robots))
    return states


def estimate(robots, part, distance_to_shelter):
    distances = [distance_to_shelter[position] for position in robots]
    return sum(distances) if part == 1 else max(distances)


def fewest_commands(robots, part, free_cells, offsets, distance_to_shelter, shelters):
    fewest_known = {robots: 0}
    estimated_total = estimate(robots, part, distance_to_shelter)
    todo = {estimated_total: [(0, robots)]}
    while True:
        while not todo.get(estimated_total):
            estimated_total += 1
        commands, state = todo[estimated_total].pop()
        if commands > fewest_known[state]:
            continue
        if all(position in shelters for position in state):
            return commands
        for next_state in next_states(state, part, free_cells, offsets):
            if commands + 1 < fewest_known.get(next_state, commands + 2):
                fewest_known[next_state] = commands + 1
                next_total = commands + 1 + estimate(next_state, part, distance_to_shelter)
                todo.setdefault(next_total, []).append((commands + 1, next_state))


product_part1 = 1
product_part2 = 1
for region in regions:
    lines = region.splitlines()
    width = max(len(line) for line in lines) + 1
    offsets = (-width, width, -1, 1)
    free_cells = set()
    robots = set()
    shelters = set()
    for row, line in enumerate(lines):
        for column, char in enumerate(line):
            position = row * width + column
            if char != "#":
                free_cells.add(position)
            if char == "@":
                robots.add(position)
            if char == "S":
                shelters.add(position)

    distance_to_shelter = {position: 0 for position in shelters}
    queue = list(shelters)
    for position in queue:
        for offset in offsets:
            neighbor = position + offset
            if neighbor in free_cells and neighbor not in distance_to_shelter:
                distance_to_shelter[neighbor] = distance_to_shelter[position] + 1
                queue.append(neighbor)

    robots = frozenset(robots)
    answer_part1 = fewest_commands(robots, 1, free_cells, offsets, distance_to_shelter, shelters)
    answer_part2 = fewest_commands(robots, 2, free_cells, offsets, distance_to_shelter, shelters)
    product_part1 *= answer_part1
    product_part2 *= answer_part2
    print(f"Region mit {len(robots)} Robotern, Part 1:", answer_part1)
    print(f"Region mit {len(robots)} Robotern, Part 2:", answer_part2)

print("Part 1:", product_part1)
print("Part 2:", product_part2)
print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
