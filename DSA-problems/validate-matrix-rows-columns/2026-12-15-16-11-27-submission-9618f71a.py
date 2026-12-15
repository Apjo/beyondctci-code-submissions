# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
# Wrong Answer: Submission produced output that did not match the expected output.
def validate_matrix_rows_columns(matrix):
    M, N = len(matrix), len(matrix[0])
    if M != N:
        return False
    seen_r = [[False]* (N+1) for _ in range(N+1)]
    seen_c = [[False]* (N+1) for _ in range(N+1)]
    for r in range(N):
        for c in range(N):
            curr = matrix[r][c]
            if curr > N:
                return False
            if seen_r[r][curr]:
                return False
            seen_r[r][curr] = True
            if seen_c[curr][c]:
                return False
            seen_c[curr][c] = True
    return True
