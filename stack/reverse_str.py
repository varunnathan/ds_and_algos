from collections import deque

# O(n) time and memory
def reverse(s):
    if not s:
        return s

    stack = deque()
    for c in s:
        stack.append(c)

    res = ""
    while stack:
        res += stack.pop()

    return res

# O(n) time and O(1) memory
def reverse_inplace(s):
    if not s:
        return s
    low = 0
    high = len(s) - 1
    while low < high:
        s[low], s[high] = s[high], s[low]
        low += 1
        high -= 1
    return "".join(s)


if __name__ == "__main__":
    print("reverse: ", reverse("Hello, World"))
    print("reverse in-place: ", reverse_inplace(list("Hello, World")))