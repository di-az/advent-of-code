def part2():

    codes = []
    total = 0
    with open("input.txt", "r") as f:
        codes = [ln.rstrip() for ln in f]

    input = ""
    for code in codes:
        input += code

    code = input

    colors = []
    cur_total = 0
    for i, color in enumerate(code):
        if color != "?":
            colors.append((i, color))

    left = 1
    right = len(code)
    while left <= right:
        # If at max size then return len of code
        if left == right:
            cur_total = right
            break

        # Try to find smallest solution
        ins = ["?"] * left
        valid = True

        for i, color in colors:
            pos = i % left

            # Position is empty
            if ins[pos] == "?":
                ins[pos] = color
            if ins[pos] != color:
                valid = False
                break

        # If found then add to total and go next
        if valid:
            cur_total = left
            # print(code, "->", ins, "=", cur_total)
            break

        left += 1

    total += cur_total

    return total


def part1():

    codes = []
    total = 0
    with open("input.txt", "r") as f:
        codes = [ln.rstrip() for ln in f]

    for code in codes:
        colors = []
        cur_total = 0
        for i, color in enumerate(code):
            if color != "?":
                colors.append((i, color))

        left = 1
        right = len(code)
        while left <= right:
            # If at max size then return len of code
            if left == right:
                cur_total = right
                break

            # Try to find smallest solution
            ins = ["?"] * left
            valid = True

            for i, color in colors:
                pos = i % left

                # Position is empty
                if ins[pos] == "?":
                    ins[pos] = color
                if ins[pos] != color:
                    valid = False
                    break

            # If found then add to total and go next
            if valid:
                cur_total = left
                # print(code, "->", ins, "=", cur_total)
                break

            left += 1

        total += cur_total

    return total


def main():
    print(part2())


main()
