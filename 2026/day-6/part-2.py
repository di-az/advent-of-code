# Made by AI
from collections import defaultdict, deque
from math import isqrt


def parse_input():
    edges = defaultdict(set)

    with open("input.txt") as f:
        for line in f:
            left, right = line.strip().split("-")

            for neighbor in right.split(","):
                edges[left].add(neighbor)
                edges[neighbor].add(left)

    return edges


def bfs(edges, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in edges[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def main():
    edges = parse_input()

    size = isqrt(len(edges))
    side = size - 1

    # Find the four corners (degree 2).
    corners = [node for node in edges if len(edges[node]) == 2]

    assert len(corners) == 4, corners

    # Calculate distances from every corner.
    distances = {corner: bfs(edges, corner) for corner in corners}

    # Opposite corners have distance 2 * side.
    opposite = max(
        ((a, b) for i, a in enumerate(corners) for b in corners[i + 1 :]),
        key=lambda pair: distances[pair[0]][pair[1]],
    )

    a, d = opposite

    # The remaining two corners are adjacent to both.
    b, c = [corner for corner in corners if corner not in opposite]

    # Establish arbitrary grid coordinates.
    # a = (0, 0)
    # b = (side, 0)
    # c = (0, side)
    # d = (side, side)

    da = distances[a]
    db = distances[b]
    dc = distances[c]

    coords = {}

    for node in edges:
        x = (da[node] - db[node] + side) // 2
        y = (da[node] - dc[node] + side) // 2

        coords[node] = (x, y)

    # Known target coordinates.
    targets = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    # Try all 8 rotations/reflections.
    def transforms(x, y):
        return [
            (x, y),
            (-x, y),
            (x, -y),
            (-x, -y),
            (y, x),
            (-y, x),
            (y, -x),
            (-y, -x),
        ]

    p1 = coords["1"]
    p2 = coords["2"]
    p3 = coords["3"]

    solution = None

    for i in range(8):
        t1 = transforms(*p1)[i]
        t2 = transforms(*p2)[i]
        t3 = transforms(*p3)[i]

        # Translation needed to place light 1.
        dx = targets["1"][0] - t1[0]
        dy = targets["1"][1] - t1[1]

        if (t2[0] + dx, t2[1] + dy) == targets["2"] and (
            t3[0] + dx,
            t3[1] + dy,
        ) == targets["3"]:
            solution = (i, dx, dy)
            break

    assert solution is not None, "No matching orientation found"

    i, dx, dy = solution

    # Calculate light 2026's final coordinates.
    x, y = transforms(*coords["2026"])[i]

    answer = (x + dx, y + dy)

    print("Light 2026:", answer)


if __name__ == "__main__":
    main()
