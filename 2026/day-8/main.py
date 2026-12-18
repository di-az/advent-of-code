from math import isqrt

"""
Part 3 solved thanks to explanation from: https://old.reddit.com/r/adventofcode/comments/1yfoqla/2026_day_8_solutions/19tuk978uaps5/

The steps are extending the seed by 1, 2, 3, ... N characters. This is arithmetic progression that Gauss famously derived the formula for in grade school: the sum of the sequence is (N(N+1))/2. Since this is concatenated to the seed, the entire length of the string is len(seed) + sum of progression(N).
We can reverse the formula (exercise for the student) to get the minimum N that gives a sum >= value. So, if we apply this to the desired password character position at 100000000000000+ something, we get the step number of the last extension, that contains the desired position.
As said before, applying the Gauss formula to the step number, plus seed length, gives the total length of the string at that step. Subtract the desired position, gives the offset into the string from the end, which is what we want because the last extension was reversed. This extension was copied starting from the step number, so adding the reverse offset to the step number gives where that character came from in the string -- and that can be a long, long, long way back.
Now we want to know where that character came from. Do the same procedure again, and keep doing it, until we get a position that is within the seed, and Bob's your uncle.
"""

"""
Gaussian progression: used to calculate length of the seed after N steps
Min n for sum: used to calculate which step generated a seed of len >= X
"""


def two():
    def gauss_progression(n):
        return (n * (n + 1)) // 2

    def min_n_for_sum(x):
        if x <= 0:
            return 0

        return (isqrt(8 * x - 7) + 1) // 2

    def password_char(seed, position):
        """
        Trace the desired character backwards until reaching the original seed.

        1. Find the step that generated the position we're looking for.
        2. Calculate the total string length after that step.
        3. Find which original position was copied into our desired position.
        4. Update the position to its original location.
        5. Repeat until the position belongs to the original seed.

        Since the extension is copied in reverse order, we use the distance
        from the end of the string to determine the original position.
        """

        seed_len = len(seed)

        while position > seed_len:
            step = min_n_for_sum(position - seed_len)

            string_len = seed_len + gauss_progression(step)

            pos_into_extension = string_len - position

            position = step + pos_into_extension

        return seed[position - 1]

    seed = "gncqthjs"
    length = 16
    password_start = 1391
    password_start += 100000000000000

    password = ""

    for position in range(password_start, password_start + length):
        password += password_char(seed, position)

    print("SOLUTION")
    print(password)


def one():
    seed = "gncqthjs"
    length = 16
    password_start = 1391

    # seed = "abcde"
    # length = 8
    # password_start = 60

    password_end = password_start + length
    i = 1
    seed_len = len(seed)

    while seed_len < password_end:
        # print("Step", i)
        # print(seed)
        j = i
        while j > 0:
            seed += seed[i + j - 2]
            j -= 1
        i += 1
        seed_len = len(seed)

    print("SOLUTION")
    print(seed[password_start - 1 : password_end - 1])


def main():
    one()
    two()


main()
