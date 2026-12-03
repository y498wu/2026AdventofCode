from collections import Counter, defaultdict

def sortInput(input: str) -> str:
    res = ""
    counter = Counter(input)
    c = 'r'
    while(counter):
        for i in range(standard.index(c) + 6, standard.index(c), -1):
            # print("standard.index(c)", standard.index(c), i)
            # print(c, standard[i])
            if standard[i] in counter:
                res += standard[i]
                counter[standard[i]] -= 1
                if counter[standard[i]] == 0:
                    counter.pop(standard[i])
                c = standard[i]
                break
    return res

def calc(input: str) -> int:
    res = 0
    input = 'r' + sortInput(input)
    for i in range(len(input) - 1):
        res += dict[input[i] + input[i + 1]]
    return res

with open("input.txt", "r", encoding="utf-8") as file:
    chars = file.read().strip()

standard = "roygbvroygbv"
dict = defaultdict(int)

for i in range(len(standard) - 1):
    for j in range(i + 1, len(standard)):
        pair = standard[i] + standard[j]
        dict[pair] = j - i

print(dict)

test1 = "vrvbvg"
test2 = "groovyyoyo"
test3 = "roygbvroygbvroygbv"

print(calc(test1))
print(calc(test2))
print(calc(test3))
print(calc(chars))