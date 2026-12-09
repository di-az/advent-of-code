def part1():
    trees = []
    with open("input.txt", "r") as f:
        trees = [ln.rstrip() for ln in f]

    squares = 0
    n = len(trees)
    m = len(trees[0])

    for i in range(n):
        for j in range(m):
            if trees[i][j] == "#":
                d = 1
                while i + d < n and j + d < m:
                    if (
                        trees[i][j + d] == "#"
                        and trees[i + d][j] == "#"
                        and trees[i + d][j + d] == "#"
                    ):
                        squares += 1
                    d += 1

    print(squares)


def part2():
    trees = []
    with open("input.txt", "r") as f:
        trees = [ln.rstrip() for ln in f]

    squares = 0
    n = len(trees)
    m = len(trees[0])

    for i in range(n):
        for j in range(m):
            if trees[i][j] == "#":
                d = 1
                while i + d < n and j + d < m:
                    if (
                        trees[i][j + d] == "#"
                        and trees[i + d][j] == "#"
                        and trees[i + d][j + d] == "#"
                    ):
                        squares += 1
                    d += 1

    print(squares)


def main():
    part1()


main()
