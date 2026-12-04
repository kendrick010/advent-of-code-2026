INPUT_FILE = "day-3/input.txt"

def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        grid = [list(line.strip()) for line in f]

    n = len(grid)
    m = len(grid[0])

    def dfs(i, j):
        count = 0
        for l in range(1, min(n-i, m-j)):
            if (
                grid[i][j + l] == "#"
                and grid[i + l][j] == "#"
                and grid[i + l][j + l] == "#"
            ):
                count += 1

        return count
        
    num_squares = 0

    for i in range(n):
        for j in range(m):
            if grid[i][j] == "#":
                num_squares += dfs(i, j)

    return num_squares

if __name__ == "__main__":
    result = main()
    print(result)