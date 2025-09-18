from collections import deque

# O(n) time and memory
def is_paranthesis_dup(s):
    if len(s) <= 3:
        return "No duplicate"

    stack = deque()
    for c in s:
        if c != ")":
            stack.append(c)
        else:
            c_s = stack.pop()
            if c_s == "(":
                return "duplicate is present"
            while c_s != "(":
                c_s = stack.pop()
    return "No duplicate"


if __name__ == "__main__":
    for s in ["((x+y))+z", "(x+y)", "((x+y)+((z)))"]:
        print(s, "\t", is_paranthesis_dup(s))
