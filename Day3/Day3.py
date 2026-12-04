with open("input.txt", "r", encoding="utf-8") as file:
    chars = file.read().strip()

grid = [list(row) for row in chars.splitlines()]

print(grid)