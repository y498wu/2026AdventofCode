with open("input.txt", "r", encoding="utf-8") as file:
    chars = file.read().strip()

# char_map = """
# #.#.#
# .....
# #.#.#
# .....
# #.#.#
# """.strip()

grid = [list(row) for row in chars.splitlines()]

res = 0
for i in range(len(grid) - 1):
    for j in range(len(grid) - 1):
        for k in range(1, len(grid) - max(i, j)):
            if grid[i][j] == grid[i][j + k] == grid[i + k][j] == grid[i + k][j + k] == '#':
                print(i, j, k)
                res += 1

print(res)