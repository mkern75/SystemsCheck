INPUT_FILE = "./data/m14_test.txt"
data = [line.rstrip('\n') for line in open(INPUT_FILE, "r")]
grid = [list(map(int, data[r].split())) for r, line in enumerate(data)]
n_rows, n_cols = len(grid), len(grid[0])
h_max = max(max(row) for row in grid)

for h in range(h_max + 1):
    print(f"h = {h}:")
    for r in range(n_rows):
        for c in range(n_cols):
            print("." if grid[r][c] < h else "#", end="")
        print()
    print()
