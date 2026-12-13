import time
from math import isqrt

start_time = time.perf_counter()

settings = {}
with open("input.txt", encoding="utf-8") as input_file:
    for line in input_file:
        if line.strip():
            key, value = line.split(":")
            settings[key.strip()] = value.strip()

seed = settings["Seed"]
password_length = int(settings["Password length"])


def letter_at(position):
    while position >= len(seed):
        offset = position - len(seed)
        finished_steps = (isqrt(8 * offset + 1) - 1) // 2
        position = 2 * finished_steps + finished_steps * (finished_steps + 1) // 2 - offset
    return seed[position]


for part, extra_offset in ((1, 0), (2, 100000000000000)):
    first_position = int(settings["Password start"]) + extra_offset - 1
    positions = range(first_position, first_position + password_length)
    password = "".join(letter_at(position) for position in positions)
    print(f"Part {part}:", password)

print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
