from collections import deque

INPUT_FILE = "day-5/input.txt"


class Microwave:

    def __init__(self, display=0):
        self.display = display

    def append(self, num):
        if self.display == 0:
            self.display = num
        else:
            self.display = int(str(self.display) + str(num))

    def multiply(self, num):
        self.display *= num

    def divide(self, num):
        self.display //= num

    def replace(self, old, new):
        self.display = int(
            str(self.display).replace(str(old), str(new))
        )

    def to_oct(self):
        self.display = int(format(self.display, "o"))

    def backspace(self):
        self.display //= 10


def apply_button(value, button):
    microwave = Microwave(value)
    button = button.strip("[]")

    if button == "oct":
        microwave.to_oct()
    elif button == "bksp":
        microwave.backspace()
    elif button.startswith("*"):
        microwave.multiply(int(button[1:]))
    elif button.startswith("/"):
        microwave.divide(int(button[1:]))
    elif "->" in button:
        old, new = map(int, button.split("->"))
        microwave.replace(old, new)
    else:
        microwave.append(int(button))

    return microwave.display


def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        buttons = f.read().split()

    # BFS
    start = 0
    visited = {start}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for button in buttons:
            temp = apply_button(current, button)

            # Apply display limit
            next_value = current if temp > 9999 else temp

            if next_value not in visited:
                visited.add(next_value)
                queue.append(next_value)

    return sum(visited)

if __name__ == "__main__":
    result = main()
    print(result)