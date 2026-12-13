import time

start_time = time.perf_counter()

with open("input.txt", encoding="utf-8") as input_file:
    board = [line.strip() for line in input_file if line.strip()]

openings = {"|": "NS", "-": "EW", "F": "ES", "7": "SW", "L": "NE", "J": "NW", "#": ""}
cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
opposite = {"N": "S", "E": "W", "S": "N", "W": "E"}
all_shapes = "|-F7LJ"

width = len(board[0]) + 2
board = ["#" * width] + ["#" + row + "#" for row in board] + ["#" * width]
neighbor_offset = {"N": -width, "E": 1, "S": width, "W": -1}
start_options = [all_shapes if tile == "." else tile for row in board for tile in row]
pipe_cells = [cell for cell, tile in enumerate(start_options) if tile != "#"]

fit_cache = {}


def keep_fitting(possible_shapes, direction, neighbor_shapes):
    key = (possible_shapes, direction, neighbor_shapes)
    if key not in fit_cache:
        back_direction = opposite[direction]
        fitting = ""
        for shape in possible_shapes:
            for neighbor_shape in neighbor_shapes:
                if (direction in openings[shape]) == (back_direction in openings[neighbor_shape]):
                    fitting += shape
                    break
        fit_cache[key] = fitting
    return fit_cache[key]


def propagate(options, queue):
    changed_cells = []
    queued = set(queue)
    for cell in queue:
        queued.discard(cell)
        possible_shapes = options[cell]
        for direction in "NESW":
            neighbor_shapes = options[cell + neighbor_offset[direction]]
            possible_shapes = keep_fitting(possible_shapes, direction, neighbor_shapes)
        if not possible_shapes:
            return None
        if possible_shapes != options[cell]:
            options[cell] = possible_shapes
            changed_cells.append(cell)
            for direction in "NESW":
                neighbor = cell + neighbor_offset[direction]
                if options[neighbor] != "#" and neighbor not in queued:
                    queued.add(neighbor)
                    queue.append(neighbor)
    return changed_cells


def loop_length(options, changed_cells):
    visited = set()
    for start_cell in changed_cells:
        if start_cell in visited or len(options[start_cell]) > 1:
            continue
        heading = openings[options[start_cell]][0]
        current_cell = start_cell + neighbor_offset[heading]
        length = 1
        while current_cell != start_cell and len(options[current_cell]) == 1:
            visited.add(current_cell)
            heading = openings[options[current_cell]].replace(opposite[heading], "")
            current_cell += neighbor_offset[heading]
            length += 1
        if current_cell == start_cell:
            return length
    return None


def solve(options):
    stack = [(options, pipe_cells, 0)]
    while stack:
        options, changed_cells, next_index = stack.pop()
        length = loop_length(options, changed_cells)
        if length is not None:
            if length == len(pipe_cells):
                return options
            continue
        while next_index < len(pipe_cells) and len(options[pipe_cells[next_index]]) == 1:
            next_index += 1
        if next_index == len(pipe_cells):
            continue
        guess_cell = pipe_cells[next_index]
        neighbors = [guess_cell + neighbor_offset[direction] for direction in "NESW"]
        for shape in options[guess_cell]:
            guess = options[:]
            guess[guess_cell] = shape
            changed_cells = propagate(guess, [neighbor for neighbor in neighbors if guess[neighbor] != "#"])
            if changed_cells is not None:
                stack.append((guess, changed_cells + [guess_cell], next_index))


def score(options):
    total = 0
    for cell in pipe_cells:
        if len(options[cell]) == 1:
            row, column = cell // width - 1, cell % width - 1
            total += cost[options[cell]] * (1 + row + 1000 * column)
    return total


options = start_options[:]
propagate(options, pipe_cells[:])
print("Part 1:", score(options))
print("Part 2:", score(solve(options)))
print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
