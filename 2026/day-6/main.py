from collections import defaultdict, deque


def part1():
    edges = defaultdict(set)

    with open("input.txt", "r") as f:
        for line in f:
            left, right = line.strip().split("-")

            for n in right.split(","):
                edges[left].add(n)
                edges[n].add(left)

    # Identify boundary nodes
    boundary = []
    for node, neigh in edges.items():
        if len(neigh) < 4:
            boundary.append(node)

    # BFS
    dist = {}
    queue = deque()

    for node in boundary:
        dist[node] = 0
        queue.append(node)

    while queue:
        cur = queue.popleft()

        for neighbor in edges[cur]:
            if neighbor not in dist:
                dist[neighbor] = dist[cur] + 1
                queue.append(neighbor)

    # Find node with max dist
    center = max(dist, key=lambda node: dist[node])

    print(center)


def main():
    print("=PART 1=")
    part1()


main()
