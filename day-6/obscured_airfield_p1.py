from collections import defaultdict, deque

INPUT_FILE = "day-6/input.txt"

def bfs(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return distances

def main():
    graph = defaultdict(list)

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                break

            source, destinations = line.split("-")
            source = int(source)

            for dest in map(int, destinations.split(",")):
                graph[source].append(dest)
                graph[dest].append(source)

    # Find the node with the smallest maximum distance
    center = min(
        graph,
        key=lambda node: max(bfs(graph, node).values())
    )

    return center
    
if __name__ == "__main__":
    result = main()
    print(result)