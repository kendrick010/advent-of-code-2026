import heapq

from collections import Counter

INPUT_FILE = "day-1/input.txt"

def main():
    # Freq lookups
    freq = Counter()
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        freq = Counter(map(int, f))

    # Most frequent
    mf_freqs = [(-count, container_id) for container_id, count in freq.items()]
    heapq.heapify(mf_freqs)
    mf_result = 1
    for _ in range(3):
        mf_result *= heapq.heappop(mf_freqs)[1]

    return mf_result

if __name__ == "__main__":
    result = main()
    print(result)