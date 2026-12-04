INPUT_FILE = "day-2/input.txt"

def main():
    colors = ["r", "o", "y", "g", "b", "v"]
    num_colors = len(colors)
    waypoints = {color: i for i, color in enumerate(colors)}

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        program = f.read().strip()

    distance = 0
    last_color = None
    for color in program:
        current = waypoints[color]

        if last_color is None:
            distance += current
        else:
            diff = (current - last_color) % num_colors
            distance += diff if diff != 0 else num_colors

        last_color = current

    return distance

if __name__ == "__main__":
    result = main()
    print(result)