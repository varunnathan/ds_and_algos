### Lee Algorithm: O(M*N) time and space
import sys
from collections import deque


mat = [
    [1, 1, 1, 1, 1, 0, 0, 1, 1, 1],
    [0, 1, 1, 1, 1, 1, 0, 1, 0, 1],
    [0, 0, 1, 0, 1, 1, 1, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 0, 1],
    [0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 0, 0, 1, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 1, 0, 1],
    [0, 1, 1, 1, 1, 1, 1, 1, 0, 0],
    [1, 1, 1, 1, 1, 0, 0, 1, 1, 1],
    [0, 0, 1, 0, 0, 1, 1, 0, 0, 1]
]

src = (0, 0)
dest = (7, 5)
R = [0, 0, 1, -1]
C = [1, -1, 0, 0]


def is_valid(arr, new_x, new_y, visited):
    if new_x < 0 or new_x >= len(arr):
        return False
    if new_y < 0 or new_y >= len(arr[0]):
        return False
    if visited[new_x][new_y] == 1:
        return False
    if arr[new_x][new_y] != 1:
        return False
    return True


def main():
    if len(mat) == 0 or mat[src[0]][src[1]] == 0 or mat[dest[0]][dest[1]] == 0:
        return -1

    q = deque()
    q.append((src[0], src[1], 0))
    visited = [[0 for _ in range(len(mat[0]))] for _ in range(len(mat))]
    visited[src[0]][src[1]] = 1
    #min_dist = sys.maxsize

    while q:
        x, y, d = q.popleft()
        if (x, y) == dest:
            return d
        for i in range(len(R)):
            new_x = x + R[i]
            new_y = y + C[i]
            if is_valid(mat, new_x, new_y, visited):
                visited[new_x][new_y] = 1
                q.append((new_x, new_y, d+1))
    """
    if min_dist != sys.maxsize:
        return min_dist
    else:
        return -1
    """
    return -1


if __name__ == "__main__":
    min_dist = main()
    print(f"Shortest Path: {min_dist}")
