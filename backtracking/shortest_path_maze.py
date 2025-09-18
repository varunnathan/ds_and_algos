import sys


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


def main():
    dist = 0
    min_dist = sys.maxsize
    if src == dest:
        return dist
    if not mat or len(mat) == 0 or mat[src[0]][src[1]] == 0 or mat[dest[0]][dest[1]] == 0:
        return -1
    visited = [[0 for _ in range(len(mat[0]))] for _ in range(len(mat))]
    min_dist = shortest_path(mat, visited, src[0], src[1], dist, min_dist)
    print(f"Shortest Path: {min_dist}")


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


def shortest_path(arr, visited, x, y, dist, min_dist):
    # end condition
    if (x, y) == dest:
        min_dist = min(min_dist, dist)
        return min_dist

    for i in range(len(R)):
        new_x = x + R[i]
        new_y = y + C[i]
        if is_valid(arr, new_x, new_y, visited):
            visited[new_x][new_y] = 1
            min_dist = shortest_path(arr, visited, new_x, new_y, dist+1, min_dist)
            visited[new_x][new_y] = 0
    return min_dist

if __name__ == "__main__":
    main()