import time

start_time = time.perf_counter()

connections = {}
with open("input.txt", encoding="utf-8") as input_file:
    for line in input_file:
        if line.strip():
            light, neighbors = line.strip().split("-")
            for neighbor in neighbors.split(","):
                connections.setdefault(light, set()).add(neighbor)
                connections.setdefault(neighbor, set()).add(light)

anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
target = "2026"


def distances_from(source):
    distance = {source: 0}
    queue = [source]
    for current in queue:
        for neighbor in connections[current]:
            if neighbor not in distance:
                distance[neighbor] = distance[current] + 1
                queue.append(neighbor)
    return distance


corners = [light for light in connections if len(connections[light]) == 2]
distance_from_corner = {corner: distances_from(corner) for corner in corners}

middle = min(connections, key=lambda light: max(distance_from_corner[corner][light] for corner in corners))
print("Part 1:", middle)

grid_size = round(len(connections) ** 0.5)
from_first_corner = distance_from_corner[corners[0]]
second_corner = next(corner for corner in corners if from_first_corner[corner] == grid_size - 1)
from_second_corner = distance_from_corner[second_corner]

grid_position = {}
for light in connections:
    to_first = from_first_corner[light]
    to_second = from_second_corner[light]
    grid_position[light] = ((to_first - to_second + grid_size - 1) // 2, (to_first + to_second - grid_size + 1) // 2)


def grid_step(from_light, to_light):
    from_x, from_y = grid_position[from_light]
    to_x, to_y = grid_position[to_light]
    return to_x - from_x, to_y - from_y


def cross(first_vector, second_vector):
    return first_vector[0] * second_vector[1] - first_vector[1] * second_vector[0]


grid_to_second = grid_step("1", "2")
grid_to_third = grid_step("1", "3")
grid_to_target = grid_step("1", target)

(first_x, first_y), (second_x, second_y), (third_x, third_y) = anchors["1"], anchors["2"], anchors["3"]
determinant = cross(grid_to_second, grid_to_third)
weight_second = cross(grid_to_target, grid_to_third)
weight_third = cross(grid_to_second, grid_to_target)
numerator_x = first_x * determinant + weight_second * (second_x - first_x) + weight_third * (third_x - first_x)
numerator_y = first_y * determinant + weight_second * (second_y - first_y) + weight_third * (third_y - first_y)
if determinant < 0:
    determinant, numerator_x, numerator_y = -determinant, -numerator_x, -numerator_y

if numerator_x % determinant == 0 and numerator_y % determinant == 0:
    print(f"Part 2: {numerator_x // determinant},{numerator_y // determinant}")
else:
    print(f"Part 2: {numerator_x / determinant},{numerator_y / determinant}  "
          f"(exakt: {numerator_x}/{determinant},{numerator_y}/{determinant})")
print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
