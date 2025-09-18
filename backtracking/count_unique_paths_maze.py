maze = [
    [1, 1, 1, 1],
    [1, 1, 0, 1],
    [0, 1, 0, 1],
    [1, 1, 1, 1]
]

# source cell
src = (0, 0)

# destination cell
dest = (3, 3)

R = [0, 0, 1, -1]
C = [1, -1, 0, 0]


def main():
    if not maze or len(maze) == 0 or maze[src[0]][src[1]] == 0 or maze[dest[0]][dest[1]] == 0:
        return 0
    path = [src]
    path_global = []
    cnt = find_count(maze, src[0], src[1], path, path_global)
    print(f"# unique paths: {cnt}")
    print(f"unique paths: {path_global}")


def is_valid(arr, x, y, path):
    if x < 0 or x >= len(arr):
        return False
    if y < 0 or y >= len(arr[0]):
        return False
    for path_x, path_y in path:
        if (x, y) == (path_x, path_y):
            return False
    if arr[x][y] == 0:
        return False
    return True


def find_count(arr, x, y, path, path_global):
    if (x, y) == dest:
        path_str = ",".join([str(x) for x in path])
        if path_str not in path_global:
            path_global.append(path_str)
            return 1
        else:
            return 0

    count = 0
    for i in range(len(R)):
        new_x = x + R[i]
        new_y = y + C[i]
        if is_valid(arr, new_x, new_y, path):
            path.append((new_x, new_y))
            count += find_count(arr, new_x, new_y, path, path_global)
            path.pop()
    return count


if __name__ == "__main__":
    main()