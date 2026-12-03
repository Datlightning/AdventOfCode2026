def display(grid):
    for i in grid:
        print(i)
        grid = []
with open('day3/input.txt') as file:
    grid = file.read().split('\n')

h,w = len(grid), len(grid[0])

def in_bounds(r,c):
    return 0<= r < h and 0 <= c < w

def is_square(y,x ,u,v):
    pts = [(y, x), (y+u, x+v), (y+u+v, x+v-u), (y+v, x-u)]
    return all(in_bounds(r, c) and grid[r][c] == '#' for r, c in pts)

p1 = 0
p2 = 0
n = max(h,w)
assert h == w
seen = set()
for y in range(h - 1):
    print(f'{y}/{h}')
    for x in range(w - 1):
        if grid[y][x] != "#":
            continue
        # u >= 0, v > 0 picks exactly one of each square's 4 side vectors -> no dupes
        for u in range(0, n):
            for v in range(1, n):
                if is_square(y, x, u, v):
                    if u == 0:
                        p1 += 1
                    p2 += 1


print(f"Part 1: {p1}")
print(f"Part 2: {p2}")

