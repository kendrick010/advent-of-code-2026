import heapq

from collections import Counter

INPUT_FILE = "day-1/input.txt"

def main():
    # Freq lookups
    freq = Counter()
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        freq = Counter(map(int, f))

    # Least frequent
    lf_freqs = [(freq, container_id) for container_id, freq in freq.items()]
    heapq.heapify(lf_freqs)
    lf_result = 1
    for _ in range(3):
        lf_result *= heapq.heappop(lf_freqs)[1]

    return lf_result

if __name__ == "__main__":
    result = main()
    print(result)