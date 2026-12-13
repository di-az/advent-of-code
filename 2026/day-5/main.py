from pprint import pprint


def calc(number: str, ins: str) -> str:
    if ins == "bksp":
        return number[:-1] if len(number) > 1 else "0"
    if ins == "oct":
        return oct(int(number))[2:]
    # Instruction with numbers
    if ins[0] == "*":
        return str(int(number) * int(ins[1:]))
    if ins[0] == "/":
        return str(int(number) // int(ins[1:]))
    if ins.isnumeric():
        return number + ins if number != 0 else ins
    else:
        old, new = ins.split("->", 2)
        return number.replace(old, new)


def part1():
    ins = []
    with open("input.txt", "r") as f:
        line = f.read()
        ins = [instruction[1:-1] for instruction in line.split()]

    res = set()

    for i in ins:
        cur_i = calc("0", i)
        res.add(int(cur_i))
        for j in ins:
            cur_j = calc(cur_i, j)
            res.add(int(cur_j))
            for k in ins:
                cur_k = calc(cur_j, k)
                res.add(int(cur_k))

    pprint(res)
    print(sum(res))


def main():
    part1()


main()
