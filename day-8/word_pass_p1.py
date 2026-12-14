import re

INPUT_FILE = "day-8/input.txt"
VALUE = re.compile(r":\s*(\S+)\s*$")


def last_value(line: str) -> str:
    m = VALUE.search(line)
    if not m:
        raise ValueError(f"No value found in line: {line!r}")
    return m.group(1)


def extend(curr_seed, min_length, step=0):
    if len(curr_seed) >= min_length:
        return curr_seed

    step += 1
    copied = curr_seed[step-1:step-1+step]
    curr_seed += copied[::-1]

    return extend(curr_seed, min_length, step)


def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    seed = last_value(lines[0])
    password_start = int(last_value(lines[1]))
    password_length = int(last_value(lines[2]))

    extended_seed = extend(seed, password_start + password_length)

    return extended_seed[password_start-1:password_start-1+password_length]
    
if __name__ == "__main__":
    result = main()
    print(result)