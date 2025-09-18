from collections import deque


def is_path_valid(maze, x, y, m, n, discovered):
    if x < 0 or x >= n:
        return False

    if y < 0 or y >= m:
        return False

    if maze[x][y] == 0:
        return False

    if discovered[x][y]:
        return False

    return True


def find_count(maze, src, dest):



if __name__ == '__main__':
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

    print("The total number of unique paths are", find_count(maze, src, dest))