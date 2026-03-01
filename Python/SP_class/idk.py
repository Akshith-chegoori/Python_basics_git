def matrix_rank(mat):
    m = [row[:] for row in mat]  # copy matrix
    rows = len(m)
    cols = len(m[0])
    rank = 0

    for col in range(cols):
        pivot = None
        for row in range(rank, rows):
            if m[row][col] != 0:
                pivot = row
                break

        if pivot is not None:
            m[rank], m[pivot] = m[pivot], m[rank]

            for r in range(rows):
                if r != rank:
                    factor = m[r][col] / m[rank][col]
                    for c in range(col, cols):
                        m[r][c] -= factor * m[rank][c]

            rank += 1

    return rank
A=[[99,100,101,102],[100,101,102,103],[101,102,103,104],[103,104,105,106]]
print("Rank of the matrix:", matrix_rank(A))
