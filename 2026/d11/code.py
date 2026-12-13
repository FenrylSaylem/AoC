import time

start_time = time.perf_counter()

program = []
with open("input.txt", encoding="utf-8") as input_file:
    for line in input_file:
        words = line.split()
        if not words:
            continue
        condition = None
        if "if" in words:
            if_index = words.index("if")
            condition = (words[if_index + 2], int(words[if_index + 3]))
        if words[2] == "acc":
            program.append(("add", int(words[4]), condition))
        else:
            program.append(("subtract", int(words[2]), condition))


def condition_holds(condition, accumulator):
    if condition is None:
        return True
    operator, limit = condition
    if operator == "<":
        return accumulator < limit
    return accumulator > limit


accumulator = 2026
for kind, amount, condition in program:
    if condition_holds(condition, accumulator):
        if kind == "add":
            accumulator = accumulator + amount
        else:
            accumulator = amount - accumulator
print("Part 1:", accumulator)


def clip(ranges, lowest, highest):
    clipped = []
    for first, last in ranges:
        first, last = max(first, lowest), min(last, highest)
        if first <= last:
            clipped.append((first, last))
    return clipped


infinity = 10 ** 30
good_ranges = [(2026, 2026)]
for kind, amount, condition in reversed(program):
    if kind == "add":
        ranges_before = [(first - amount, last - amount) for first, last in good_ranges]
    else:
        ranges_before = [(amount - last, amount - first) for first, last in good_ranges]

    if condition is None:
        new_ranges = ranges_before
    elif condition[0] == "<":
        limit = condition[1]
        new_ranges = clip(ranges_before, -infinity, limit - 1) + clip(good_ranges, limit, infinity)
    else:
        limit = condition[1]
        new_ranges = clip(ranges_before, limit + 1, infinity) + clip(good_ranges, -infinity, limit)

    new_ranges.sort()
    good_ranges = []
    for first, last in new_ranges:
        if good_ranges and first <= good_ranges[-1][1] + 1:
            good_ranges[-1] = (good_ranges[-1][0], max(good_ranges[-1][1], last))
        else:
            good_ranges.append((first, last))

print("Part 2:", sum(last - first + 1 for first, last in good_ranges))
print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
