N = 8
mat = [['-' for _ in range(N)] for _ in range(N)]


def print_solution(mat):
    for r in mat:
        print(str(r).replace(',', '').replace('\'', ''))
    print()


def is_safe(mat, r, c):
    for i in range(r):
        if mat[i][c] == 'Q':
            return False

    (i, j) = (r, c)
    while i >= 0 and j >= 0:
        if mat[i][j] == 'Q':
            return False
        i -= 1
        j -= 1

    (i, j) = (r, c)
    while i >= 0 and j < len(mat[0]):
        if mat[i][j] == 'Q':
            return False
        i -= 1
        j += 1

    return True


def n_queens(mat, r):
    # end criterion
    if r == len(mat[0]):
        print_solution(mat)
        return

    for i in range(len(mat[0])):
        if is_safe(mat, r, i):
            mat[r][i] = 'Q'
            n_queens(mat, r+1)
            mat[r][i] = '-'


if __name__ == "__main__":
    n_queens(mat, r=0)
