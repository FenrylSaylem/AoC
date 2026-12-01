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

top3high = sorted(items, key=lambda x: x[1], reverse=True)[:3]
top3low = sorted(items, key=lambda x: x[1], reverse=False)[:3]

resultHigh = 1
for value, _ in top3high:
    resultHigh *= value

resultLow = 1
for value, _ in top3low:
    resultLow *= value

print(resultHigh, resultLow)