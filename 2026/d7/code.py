import time

start_time = time.perf_counter()


def greatest_common_divisor(first, second):
    while second:
        first, second = second, first % second
    return first


def eliminate(row, pivot_row, place):
    coefficients, right_x, right_y = row
    pivot_coefficients, pivot_x, pivot_y = pivot_row
    pivot_factor = pivot_coefficients[place]
    row_factor = coefficients[place]
    new_coefficients = {}
    for name in set(coefficients) | set(pivot_coefficients):
        coefficient = pivot_factor * coefficients.get(name, 0) - row_factor * pivot_coefficients.get(name, 0)
        if coefficient != 0:
            new_coefficients[name] = coefficient
    new_x = pivot_factor * right_x - row_factor * pivot_x
    new_y = pivot_factor * right_y - row_factor * pivot_y
    return new_coefficients, new_x, new_y


def shorten(row):
    coefficients, right_x, right_y = row
    divisor = greatest_common_divisor(abs(right_x), abs(right_y))
    for coefficient in coefficients.values():
        divisor = greatest_common_divisor(divisor, abs(coefficient))
    shortened = {name: coefficient // divisor for name, coefficient in coefficients.items()}
    return shortened, right_x // divisor, right_y // divisor


equations = []
with open("input.txt", encoding="utf-8") as input_file:
    for line in input_file:
        words = line.split()
        if not words:
            continue
        place = words[0]
        if words[2] == "at":
            position_x, position_y = words[3].split(",")
            equations.append(({place: 1}, int(position_x), int(position_y)))
        elif words[3] == "from":
            offset_x, offset_y = words[2].split(",")
            equations.append(({place: 1, words[4]: -1}, int(offset_x), int(offset_y)))
        elif words[2] == "between":
            equations.append(({place: 2, words[3]: -1, words[5]: -1}, 0, 0))

pivot_rows = {}
contradictions = 0
for row in equations:
    reducible = [name for name in row[0] if name in pivot_rows]
    while reducible:
        row = eliminate(row, pivot_rows[reducible[0]], reducible[0])
        reducible = [name for name in row[0] if name in pivot_rows]
    coefficients, right_x, right_y = row
    if not coefficients:
        if right_x != 0 or right_y != 0:
            contradictions += 1
        continue
    pivot_rows[min(coefficients)] = shorten(row)

for place in sorted(pivot_rows, reverse=True):
    row = pivot_rows[place]
    for other in [name for name in row[0] if name != place and name in pivot_rows]:
        row = eliminate(row, pivot_rows[other], other)
    pivot_rows[place] = shorten(row)

known_positions = {}
for place, (coefficients, right_x, right_y) in pivot_rows.items():
    if len(coefficients) == 1:
        factor = coefficients[place]
        position_x = right_x // factor if right_x % factor == 0 else right_x / factor
        position_y = right_y // factor if right_y % factor == 0 else right_y / factor
        known_positions[place] = (position_x, position_y)

for part, place in ((1, "SHOVEL"), (2, "X")):
    if place in known_positions:
        print(f"Part {part}: {known_positions[place][0]},{known_positions[place][1]}")
    else:
        print(f"Part {part}: {place} ist nicht eindeutig bestimmt")
print(f"({len(known_positions)} Orte bestimmt, {contradictions} Widersprüche)")
print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
