import re

with open("input.txt", encoding="utf-8") as f:
    buttons = re.findall(r"\[(.*?)\]", f.read())

# Part 1: höchstens 3 Tastendrücke, kein Limit | Part 2: beliebig viele, max. 4 Stellen
parts = [(3, None), (None, 9999)]

for part, (max_presses, max_value) in enumerate(parts, 1):
    reached = {0}
    frontier = {0}
    presses = 0

    while frontier and (max_presses is None or presses < max_presses):
        next_values = set()
        for value in frontier:
            for button in buttons:
                if button == "oct":
                    new = int(oct(value)[2:])
                elif button == "bksp":
                    new = int(str(value)[:-1] or "0")
                elif button.startswith("*"):
                    new = value * int(button[1:])
                elif button.startswith("/"):
                    new = value // int(button[1:])
                elif "->" in button:
                    a, b = button.split("->")
                    new = int(str(value).replace(a, b))
                else:
                    new = int(button) if value == 0 else int(str(value) + button)

                if max_value is not None and new > max_value:
                    continue            # Button tut nichts
                if new not in reached:
                    next_values.add(new)

        reached |= next_values
        frontier = next_values
        presses += 1

    print(f"Part {part}:", sum(reached))