char_ecken = "#"
diagonals=True

with open("input.txt", encoding="utf-8") as f:
    lines = ["".join(l.split()) for l in f]
lines = [l for l in lines]

grid = {(x, y) for y, l in enumerate(lines)
            for x, c in enumerate(l)
                if (c==char_ecken)}

n = max(len(lines), max((len(z) for z in lines), default=0))
count = 0

for pos_x, pos_y in grid:
    for a in range(1, n):
        for b in range(0, n if diagonals else 1):
            if ((pos_x + a, pos_y + b) in grid
                    and (pos_x + a - b, pos_y + b + a) in grid
                    and (pos_x - b, pos_y + a) in grid):
                count += 1

print(count)