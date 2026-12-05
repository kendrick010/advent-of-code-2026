INPUT_FILE = "day-4/input.txt"

def min_instructions(barcode):
    # For every instruction length, check positionally if every modulo
    # position/color matches.

    n = len(barcode)
    for l in range(1, n + 1):
        valid = True

        for i in range(n):
            for j in range(i + l, n, l):
                if (barcode[i] != '?' and barcode[j] != '?' and barcode[i] != barcode[j]):
                    valid = False
                    break

            if not valid:
                break

        if valid:
            return l

    return n

def main():
    total_instructions = 0

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        for line in f:
            barcode = line.strip()
            if barcode:
                total_instructions += min_instructions(barcode)

    return total_instructions

if __name__ == "__main__":
    result = main()
    print(result)