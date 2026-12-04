import time

char_ecken = "#"

with open("input.txt", encoding="utf-8") as f:
    lines = ["".join(l.split()) for l in f]

grid = {(x, y) for y, l in enumerate(lines)
        for x, c in enumerate(l) if c == char_ecken}
n = max(len(lines), max((len(l) for l in lines), default=0))

# Part 1: achsenparallele Quadrate
start = time.perf_counter()
count1 = 0
for px, py in grid:
    for a in range(1, n):
        if ((px + a, py) in grid
                and (px, py + a) in grid
                and (px + a, py + a) in grid):
            count1 += 1
t1 = time.perf_counter() - start
print(f"Part 1: {count1}  ({t1:.4f} s)")

# Part 2: schräge Quadrate (Kantenvektor (x, y) mit x > 0, y > 0)
start = time.perf_counter()
count2 = 0
for px, py in grid:
    for qx, qy in grid:
        x, y = qx - px, qy - py
        if x > 0 and y > 0:
            if (qx - y, qy + x) in grid and (px - y, py + x) in grid:
                count2 += 1
t2 = time.perf_counter() - start
print(f"Part 2: {count2}  ({t2:.4f} s)")

print(f"Gesamt: {count1 + count2}  ({t1 + t2:.4f} s)")