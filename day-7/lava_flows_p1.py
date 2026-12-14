INPUT_FILE = "day-7/input.txt"


def main():
    instructions = {}
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                tokens = line.split()
                instructions[tokens[0]] = tokens

    coordinates = {}
    stack = ["SHOVEL"]

    while stack:
        point = stack[-1]
        if point in coordinates:
            stack.pop()
            continue

        tokens = instructions[point]

        # Exact coordinates
        if tokens[2] == "at":
            x, y = tokens[3].split(",")
            coordinates[point] = (int(x), int(y))
            
            stack.pop()

        # Displacement
        elif tokens[3] == "from":
            source = tokens[4]
            if source not in coordinates:
                stack.append(source)
                continue

            dx, dy = tokens[2].split(",")
            sx, sy = coordinates[source]
            coordinates[point] = (sx + int(dx), sy + int(dy))

            stack.pop()

        # Middle
        elif tokens[2] == "between":
            a, b = tokens[3], tokens[5]
            missing = [p for p in (a, b) if p not in coordinates]
            if missing:
                stack.extend(missing)
                continue

            ax, ay = coordinates[a]
            bx, by = coordinates[b]
            coordinates[point] = ((ax + bx) // 2, (ay + by) // 2)

            stack.pop()

    return coordinates["SHOVEL"]

    
if __name__ == "__main__":
    result = main()
    print(result)