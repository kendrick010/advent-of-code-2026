INPUT_FILE = "day-9/input.txt"

U, D, L, R = (-1, 0), (1, 0), (0, -1), (0, 1)
OPP = {U: D, D: U, L: R, R: L}
SHAPES = {
    "|": {U, D}, "-": {L, R},
    "F": {D, R}, "7": {D, L},
    "L": {U, R}, "J": {U, L},
}
COSTS = {"|": 2, "-": 3,  "F": 5, "7": 7, "L": 11, "J": 13}


def policy(i, j, board):
    h, w = len(board), len(board[0])

    blocked = set()
    missing = set()

    for delta in (U, D, L, R):
        ni, nj = i+delta[0], j+delta[1]

        if not (0 <= ni < h and 0 <= nj < w):
            blocked.add(delta)
            continue

        n_shape = board[ni][nj]
        if n_shape == ".":
            continue    # keep searching

        # See if connection
        if n_shape in SHAPES and OPP[delta] in SHAPES[n_shape]:
            missing.add(delta)

    return [
        shape for shape, deltas in SHAPES.items()
        if not deltas & blocked
    ]

def connect(i, j, board):
    h, w = len(board), len(board[0])

    for i in range(i, h):
        for j in range(j, w):
            candidates = policy(i, j, board)

            for shape in candidates:
                board[i][j] = shape
                


def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        board = [list(line.strip()) for line in f if line.strip()]


if __name__ == "__main__":
    result = main()
    print(result)