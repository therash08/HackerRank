import sys


def solve():

    try:
        s = sys.stdin.readline().strip()
        if not s:

            return

        t = sys.stdin.readline().strip()
        if not t:
            return

    except EOFError:

        return

    # 1. Reverse the string s using Python's slicing feature [::-1]
    reversed_s = s[::-1]

    # 2. Compare the reversed string with the second input string t
    if reversed_s == t:
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    solve()
