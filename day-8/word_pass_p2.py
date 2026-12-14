import re

INPUT_FILE = "day-8/input.txt"

VALUE = re.compile(r":\s*(\S+)\s*$")
PASSWORD_OFFSET = 100000000000000


def last_value(line: str) -> str:
    m = VALUE.search(line)
    if not m:
        raise ValueError(f"No value found in line: {line!r}")
    return m.group(1)


def backward(seed: str, index: int):
    lengths = [len(seed)]

    # Track lengths per step
    while lengths[-1] <= index:
        step = len(lengths)
        old_length = lengths[-1]
        copied_length = min(step, old_length - (step-1))
        lengths.append(old_length + copied_length)

    # Trace the index backward through the extensions.
    for step in range(len(lengths) - 1, 0, -1):
        old_length = lengths[step - 1]

        if index >= old_length:
            offset = index - old_length
            index = (step - 1) + (step - 1) - offset

    return seed[index]

def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    seed = last_value(lines[0])
    password_start = int(last_value(lines[1])) + PASSWORD_OFFSET
    password_length = int(last_value(lines[2]))

    # Build password by building each step backwards
    return "".join(
        backward(seed, i)
        for i in range(password_start-1, password_start-1+password_length)
    )
    
if __name__ == "__main__":
    result = main()
    print(result)