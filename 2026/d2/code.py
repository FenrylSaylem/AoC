import time

start_time = time.perf_counter()

with open("input.txt", encoding="utf-8") as input_file:
    instructions = input_file.read().strip()

color_order = "roygbv"
full_round = len(color_order)


def steps_between(from_color, to_color):
    return (color_order.index(to_color) - color_order.index(from_color) - 1) % full_round + 1


total_steps = 0
current_color = "r"
for next_color in instructions:
    total_steps += steps_between(current_color, next_color)
    current_color = next_color
print(total_steps)

total_steps = 0
current_color = "r"
for next_color in "rvbgyo":
    occurrences = instructions.count(next_color)
    if occurrences:
        total_steps += steps_between(current_color, next_color) + (occurrences - 1) * full_round
        current_color = next_color
print(total_steps)
print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
