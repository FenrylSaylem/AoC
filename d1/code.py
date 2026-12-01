items = []

with open("input.txt", "r", encoding="utf-8") as f:
    for line in f:
        value = int(line.strip());
        for item in items:
            if item[0] == value:
                item[1] += 1
                break
        else:
            items.append([value, 1])

top3 = sorted(items, key=lambda x: x[1], reverse=False)[:3]

print(top3)

result = 1
for value, _ in top3:
    result *= value

print(result)