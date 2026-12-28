from collections import deque
from math import prod


def part1():
    directions = [[0, 1], [1, 0], [-1, 0], [0, -1]]
    regions = []
    with open("input.txt", "r") as f:
        cur = []
        for line in f:
            if line.strip() == "":
                regions.append(cur)
                cur = []
            else:
                cur.append(list(line))

        if cur:
            regions.append(cur)

    results = []
    # print(regions[0])
    for region in regions:
        starts = []
        shelters = []
        for y in range(len(region)):
            for x in range(len(region[0])):
                if region[y][x] == "@":
                    starts.append((y, x))
                elif region[y][x] == "S":
                    shelters.append((y, x))

        n = len(starts)
        costs = []

        for start in starts:
            queue = deque([(start[0], start[1], 0)])
            seen = set(start)
            distances = {}

            while queue:
                y, x, dist = queue.popleft()

                if region[y][x] == "S":
                    distances[(y, x)] = dist

                for dy, dx in directions:
                    ny, nx = y + dy, x + dx

                    if not (0 <= ny < len(region) and 0 <= nx < len(region[ny])):
                        continue

                    if region[ny][nx] not in (".", "S"):
                        continue

                    if (ny, nx) in seen:
                        continue

                    seen.add((ny, nx))
                    queue.append((ny, nx, dist + 1))

            costs.append([distances.get(shelter, float("inf")) for shelter in shelters])

        dp = {0: 0}

        for i in range(n):
            new_dp = {}

            for mask, cost in dp.items():
                for j in range(len(shelters)):
                    if mask & (1 << j):
                        continue

                    new_mask = mask | (1 << j)
                    new_cost = cost + costs[i][j]

                    new_dp[new_mask] = min(new_dp.get(new_mask, float("inf")), new_cost)

            dp = new_dp

        answer = dp.get((1 << n) - 1, float("inf"))
        results.append(answer)

        print("Region minimum:", answer)

    print("Product:", prod(results))

    # print(starts)


def main():
    part1()


main()
