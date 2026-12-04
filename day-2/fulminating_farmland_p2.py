from collections import Counter

INPUT_FILE = "day-2/input.txt"

def main():
    colors = ["r", "o", "y", "g", "b", "v"]
    num_colors = len(colors)

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        counter = Counter(f.read().strip())

    distance = 0
    current = 0  # Start at red

    # Greedy pick first color
    while sum(counter.values()) > 0:
        for offset in range(num_colors):
            next_color = (current - offset) % num_colors
            color = colors[next_color]

            if counter[color] > 0:
                distance += num_colors - offset
                counter[color] -= 1
                current = next_color
                break

    return distance

if __name__ == "__main__":
    result = main()
    print(result)