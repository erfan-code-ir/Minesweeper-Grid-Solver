# Project: Minesweeper Grid Solver
# Goal: Calculate the number of surrounding bombs for each cell

# Reading dimensions of the grid
n, m = map(int, input().split())

# Creating the grid with padding to avoid boundary errors
grid = [[0] * (m + 2) for i in range(n + 2)]

# Placing bombs on the grid
k = int(input())
for i in range(k):
    x, y = map(int, input().split())
    grid[x][y] = '*'

def check(x, y):
    # Coordinates of the 8 possible neighbors
    pos = [-1, 0, +1]
    if grid[x][y] != '*':
        for i in pos:
            for j in pos:
                # Ensure we don't count the cell itself
                if i != 0 or j != 0:
                    if grid[x + i][y + j] == '*':
                        grid[x][y] += 1

# Calculate bomb counts for each cell
for i in range(1, n + 1):
    for j in range(1, m + 1):
        check(i, j)

# Printing the grid: using join to avoid trailing spaces
for i in range(1, n + 1):
    row = [str(grid[i][j]) for j in range(1, m + 1)]
    print(' '.join(row))
