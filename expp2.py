
grid = [
    [0, 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 0, 1],
    [0, 0, 0, 0, 0]
]

stack = [(0, 0)]
visited = set()
total = 0

while stack:
    r, c = stack.pop()

    if (r, c) in visited:
        continue

    if r < 0 or r >= 5 or c < 0 or c >= 5:
        continue

    if grid[r][c] == 1:
        continue

    visited.add((r, c))
    total += 10

    print("Visited:", r, c)

    stack.append((r+1, c))
    stack.append((r-1, c))
    stack.append((r, c+1))
    stack.append((r, c-1))

print("Total reward:", total)
