from collections import Counter

with open("input.txt", "r", encoding="utf-8") as f:
    inp_string = f.read()

prog = 'roygbv' * 2
def distance(char_from, char_to):
    return prog[prog.index(char_from)+1:].index(char_to)+1

res = 0
last_instruction = 'r'

for current_char in inp_string:
    res += distance(last_instruction, current_char)
    last_instruction = current_char
print(res)

count = Counter(inp_string)

res = 0
last_instruction = 'r'

for current_char in 'rvbgyo':
    if current_char in count: 
        res += distance(last_instruction, current_char) + (count[current_char]-1) * 6
        last_instruction = current_char
print(res)