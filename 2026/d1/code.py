import time

start_time = time.perf_counter()

count_per_value = {}
with open("input.txt", encoding="utf-8") as input_file:
    for line in input_file:
        value = int(line)
        count_per_value[value] = count_per_value.get(value, 0) + 1

product_most_common = 1
for value in sorted(count_per_value, key=count_per_value.get, reverse=True)[:3]:
    product_most_common *= value

product_least_common = 1
for value in sorted(count_per_value, key=count_per_value.get)[:3]:
    product_least_common *= value

print(product_most_common, product_least_common)
print(f"Zeit: {time.perf_counter() - start_time:.4f} s")
