class Node:
    def __init__(self, x, y):
        self.first = x
        self.second = y


mat = [
    [7, 1, 3, 5, 3, 6, 1, 1, 7, 5],
    [2, 3, 6, 1, 1, 6, 6, 6, 1, 2],
    [6, 1, 7, 2, 1, 4, 7, 6, 6, 2],
    [6, 6, 7, 1, 3, 3, 5, 1, 3, 4],
    [5, 5, 6, 1, 5, 4, 6, 1, 7, 4],
    [3, 5, 5, 2, 7, 5, 3, 4, 3, 6],
    [4, 1, 4, 3, 6, 4, 5, 3, 2, 6],
    [4, 4, 1, 7, 4, 3, 3, 1, 4, 2],
    [4, 4, 5, 1, 5, 2, 3, 5, 3, 5],
    [3, 6, 3, 5, 2, 2, 6, 4, 2, 1]
]

src = Node(0, 0)
N = len(mat)
dest = Node(N-1, N-1)
R = [0, 0, 1, -1]
C = [1, -1, 0, 0]


def main():
    if not mat or len(mat) == 0:
        return 0

    path = []
    if find_path(mat, path, src):
        print_path(path)


def print_path(path):
    print("->".join([str((n.first, n.second)) for n in path]))


def is_valid(arr, path, new_node):
    if new_node.first < 0 or new_node.first >= len(arr):
        return False
    if new_node.second < 0 or new_node.second >= len(arr[0]):
        return False
    for n in path:
        if n.first == new_node.first and n.second == new_node.second:
            return False
    return True


def find_path(arr, path, src_node):
    if src_node.first == dest.first and src_node.second == dest.second:
        return True

    for i in range(len(R)):
        v = arr[src_node.first][src_node.second]
        new_first = src_node.first + R[i] * v
        new_second = src_node.second + C[i] * v
        new_node = Node(new_first, new_second)
        if is_valid(arr, path, new_node):
            path.append(new_node)
            out = find_path(arr, path, new_node)
            if out:
                return True
            else:
                path.pop()

    return False


if __name__ == "__main__":
    main()