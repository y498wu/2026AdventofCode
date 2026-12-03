from collections import defaultdict

def calc(input: str) -> int:
    res = 0
    input = 'r' + input
    for i in range(len(input) - 1):
        res += dict[input[i] + input[i + 1]]
    return res

with open("input.txt", "r", encoding="utf-8") as file:
    chars = file.read()

standard = "roygbvroygbv"
dict = defaultdict(int)

for i in range(len(standard) - 1):
    for j in range(i + 1, len(standard)):
        pair = standard[i] + standard[j]
        dict[pair] = j - i

print(dict)

test1 = "roygbv"
test2 = "vbgyor"
test3 = "vvvvvv"

print(calc(test1))
print(calc(test2))
print(calc(test3))
print(calc(chars))