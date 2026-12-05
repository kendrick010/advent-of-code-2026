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
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
        barcode = "".join(l.strip() for l in lines)

    return min_instructions(barcode)

if __name__ == "__main__":
    result = main()
    print(result)