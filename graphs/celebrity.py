def find_celebrity(mat):
    if not mat:
        return -1

    n = len(mat)
    i, j = 0, n-1
    while i < j:
        if mat[j][i] == 1:
            j -= 1
        else:
            i += 1

    candidate = i

    for i in range(n):
        if i != candidate:
            if mat[i][candidate] == 0 or mat[candidate][i] == 1:
                return -1

    return candidate