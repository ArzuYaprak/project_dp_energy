def floyd_warshall(matrix):
    """
    matrix: NxN adjacency matrix
    returns updated matrix with shortest paths
    """
    n = len(matrix)

    for k in range(n):
        for i in range(n):
            for j in range(n):
                matrix[i][j] = min(matrix[i][j], matrix[i][k] + matrix[k][j])

    return matrix
