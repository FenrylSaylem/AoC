with open("input.txt", encoding="utf-8") as f:
    codes = f.read().splitlines()

wildcard = "?"
parts = [codes, ["".join(codes)]]   # Part 1: jeder Code einzeln, Part 2: alle zusammen

for part, code_list in enumerate(parts, 1):
    total = 0
    for code in code_list:
        for size in range(1, len(code) + 1):
            found = True
            for j in range(size):
                repeated_color = wildcard
                for c in code[j::size]:
                    if c == wildcard or c == repeated_color:
                        continue
                    elif repeated_color == wildcard:
                        repeated_color = c
                    else:
                        found = False
                        break
                if not found:
                    break

            if found:
                total += size
                break
    print(f"Part {part}:", total)