from collections import deque

row, col = map(int, input().split())
grid = [input() for_ in range(row)]

for r in range(row):
    for c in range(col):
        if grid[r][c] == 'A':
            start = (r, c)
d = [[-1]*col for _ in range(row)]
d[start[0]][start[1]] = 0
queue = deque([start])

while queue:
    r, c = queue.popleft()
    if grid[r][c] == 'B':
        print(d[r][c])
        break
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] != '#' and d[nr][nc] == -1:
            d[nr][nc] = d[r][c] + 1
            queue.append((nr, nc))
else:
    print(-1)