from collections import defaultdict


with open("input.txt", "r", encoding="utf-8") as file:
    nums = file.read().splitlines()

# print(nums)

counts = defaultdict(int)
for n in nums:
    counts[n] += 1

top_3_keys = sorted(counts, key=counts.get, reverse=False)[:3]
print(top_3_keys)

res = int(top_3_keys[0]) * int(top_3_keys[1]) * int(top_3_keys[2])
print(res)