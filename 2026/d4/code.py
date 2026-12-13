import time

start_time = time.perf_counter()

with open("input.txt", encoding="utf-8") as input_file:
    codes = input_file.read().splitlines()

wildcard = "?"


def shortest_period(code):
    for period in range(1, len(code) + 1):
        if all(len(set(code[offset::period]) - {wildcard}) <= 1 for offset in range(period)):
            return period
    return 0


print("Part 1:", sum(shortest_period(code) for code in codes))
print("Part 2:", shortest_period("".join(codes)))
print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
