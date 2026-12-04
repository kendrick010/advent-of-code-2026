INPUT_FILE = "day-3/input.txt"

def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        grid = [list(line.strip()) for line in f]

    # im tapping out :( ...

if __name__ == "__main__":
    result = main()
    print(result)