def part2():
    instructions: list[str] = []
    with open("test.txt", "r") as f:
        for line in f:
            instructions.append(line.strip())

    # acc = 2026
    acc = 412

    for ins in instructions:
        operation = ""
        cond = ""
        if "if" in ins:
            operation, cond = ins.split("if")
        else:
            operation = ins
        operation = operation.strip()
        cond = cond.strip()

        if cond:
            *_, rhs = cond.split(" ")
            if "<" in cond:
                if not acc < int(rhs):
                    continue
            else:
                if not acc > int(rhs):
                    continue

        if "+" in operation:
            x = int(operation.split(" ")[-1])
            acc = acc + x
        else:
            x = int(operation.split(" ")[2])
            acc = x - acc

    print(acc)


def part1():
    instructions: list[str] = []
    with open("input.txt", "r") as f:
        for line in f:
            instructions.append(line.strip())

    acc = 2026
    for ins in instructions:
        operation = ""
        cond = ""
        if "if" in ins:
            operation, cond = ins.split("if")
        else:
            operation = ins
        operation = operation.strip()
        cond = cond.strip()

        if cond:
            *_, rhs = cond.split(" ")
            if "<" in cond:
                if not acc < int(rhs):
                    continue
            else:
                if not acc > int(rhs):
                    continue

        if "+" in operation:
            x = int(operation.split(" ")[-1])
            acc = acc + x
        else:
            x = int(operation.split(" ")[2])
            acc = x - acc

    print(acc)


def main():
    # part1()
    part2()


main()
