import time

start_time = time.perf_counter()

corners = []
with open("input.txt", encoding="utf-8") as input_file:
    for row, line in enumerate(input_file):
        for column, char in enumerate(line.strip()):
            if char == "#":
                corners.append((row, column))
corner_set = set(corners)

straight_squares = 0
tilted_squares = 0
for index, (first_row, first_column) in enumerate(corners):
    for second_row, second_column in corners[index + 1:]:
        step_right = second_column - first_column
        step_down = second_row - first_row
        if step_right <= 0:
            continue
        third_corner = (second_row + step_right, second_column - step_down)
        fourth_corner = (first_row + step_right, first_column - step_down)
        if third_corner in corner_set and fourth_corner in corner_set:
            if step_down == 0:
                straight_squares += 1
            else:
                tilted_squares += 1

print("Part 1:", straight_squares)
print("Part 2:", tilted_squares)
print("Gesamt:", straight_squares + tilted_squares)
print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
