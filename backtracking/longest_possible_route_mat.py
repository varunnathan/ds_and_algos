import sys

mat = [
    [1, 0, 1, 1, 1, 1, 0, 1, 1, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 1, 1],
    [1, 1, 1, 0, 1, 1, 0, 1, 0, 1],
    [0, 0, 0, 0, 1, 0, 0, 1, 0, 0],
    [1, 0, 0, 0, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [1, 0, 0, 0, 1, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 0, 0, 1, 1],
    [1, 1, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 0, 1, 0, 0]
]

src = (0, 0)
dest = (5, 7)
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
    if not mat or len(mat) == 0 or mat[src[0]][src[1]] == 0 or mat[dest[0]][dest[1]] == 0:
        return -1
    visited = [[0 for _ in range(len(mat[0]))] for _ in range(len(mat))]
    dist = 0
    max_dist = -sys.maxsize
    max_dist = longest_path(mat, visited, src[0], src[1], dist, max_dist)
    print(f"Longest Path: {max_dist}")


def longest_path(arr, visited, x, y, dist, max_dist):
    # end criterion
    if (x, y) == dest:
        max_dist = max(max_dist, dist)
        return max_dist

    for i in range(4):
        new_x = x + R[i]
        new_y = y + C[i]
        if is_valid(arr, new_x, new_y, visited):
            visited[new_x][new_y] = 1
            max_dist = longest_path(arr, visited, new_x, new_y, dist+1, max_dist)
            visited[new_x][new_y] = 0
    return max_dist


if __name__ == "__main__":
    main()