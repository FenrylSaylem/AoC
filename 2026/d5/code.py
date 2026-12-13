import time

start_time = time.perf_counter()

with open("input.txt", encoding="utf-8") as input_file:
    buttons = [token.strip("[]") for token in input_file.read().split()]


def press(button, value):
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return int(str(value)[:-1] or "0")
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:])
    if "->" in button:
        old_digits, new_digits = button.split("->")
        return int(str(value).replace(old_digits, new_digits))
    if value == 0:
        return int(button)
    return int(str(value) + button)


for part, max_presses, max_value in ((1, 3, None), (2, None, 9999)):
    reached_values = {0}
    newest_values = {0}
    presses = 0
    while newest_values and presses != max_presses:
        next_values = set()
        for value in newest_values:
            for button in buttons:
                new_value = press(button, value)
                if new_value not in reached_values and (max_value is None or new_value <= max_value):
                    next_values.add(new_value)
        reached_values |= next_values
        newest_values = next_values
        presses += 1
    print(f"Part {part}:", sum(reached_values))

print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
