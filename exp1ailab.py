
from collections import deque

# 5x5 Grid
grid = [
    ['S', 0, 'x', 0, 0],
    [0, 0, 'x', 0, 'x'],
    ['x', 0, 0, 0, 0],
    ['x', 'x', 'x', 0, 'x'],
    [0, 0, 0, 0, 'G']
]

# Create Graph
graph = {}

for i in range(5):
    for j in range(5):
        if grid[i][j] != 'x':
            graph[(i,j)] = []

            for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
                x = i + dx
                y = j + dy

                if 0 <= x < 5 and 0 <= y < 5:
                    if grid[x][y] != 'x':
                        graph[(i,j)].append((x,y))

# BFS
start = (0,0)
goal = (4,4)

queue = deque([start])
visited = {start}
parent = {}

while queue:
    node = queue.popleft()

    if node == goal:
        break

    for n in graph[node]:
        if n not in visited:
            visited.add(n)
            parent[n] = node
            queue.append(n)

# Find shortest distance
if goal in visited:
    path = []
    node = goal

    while node != start:
        path.append(node)
        node = parent[node]

    path.append(start)
    path.reverse()

    print("Shortest Path:", path)
    print("Shortest Distance:", len(path)-1)

else:
    print("Goal Not Found")
