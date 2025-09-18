N = 5
visited = [[0 for _ in range(N)] for _ in range(N)]
pos = 1
R = [2, 2, 1, 1, -1, -1, -2, -2]
C = [1, -1, 2, -2, 2, -2, 1, -1]


def is_valid(x, y):
    if x < 0 or x >= N:
        return False
    if y < 0 or y >= N:
        return False
    return True


def knight_tour(visited, x, y, pos):
    if pos >= N * N:
        for r in visited:
            print(r)
        print()
        return

    for i in range(len(R)):
        new_x = x + R[i]
        new_y = y + C[i]
        if is_valid(new_x, new_y) and visited[new_x][new_y] == 0:
            visited[new_x][new_y] = pos
            knight_tour(visited, new_x, new_y, pos+1)
            visited[new_x][new_y] = 0


def knightTour(visited, x, y, pos):
    # mark the current square as visited
    visited[x][y] = pos

    # if all squares are visited, print the solution
    if pos >= N * N:
        for r in visited:
            print(r)
        print()
        # backtrack before returning
        visited[x][y] = 0
        return

    # check for all eight possible movements for a knight
    # and recur for each valid movement
    for k in range(8):

        # get the new position of the knight from the current
        # position on the chessboard
        newX = x + R[k]
        newY = y + C[k]

        # if the new position is valid and not visited yet
        if is_valid(newX, newY) and visited[newX][newY] == 0:
            knightTour(visited, newX, newY, pos + 1)

    # backtrack from the current square and remove it from the current path
    visited[x][y] = 0


if __name__ == "__main__":
    #knight_tour(visited, 0, 0, pos)
    knightTour(visited, 0, 0, pos)