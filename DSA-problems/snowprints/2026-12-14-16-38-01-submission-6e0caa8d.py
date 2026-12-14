# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
# Wrong Answer: Submission produced output that did not match the expected output.
def snowprints(field):
    ans = float("inf")
    M, N = len(field), len(field[0])
    lo, hi = 0, N - 1

    def find_ones(idx):
        start = 0
        one_loc = -1
        while start < M:
            if field[start][idx] == 1:
                one_loc = start
                break
            start+=1
        return one_loc

    while lo < hi:
        ones_lo = find_ones(lo)
        if ones_lo == -1:
            lo+=1
        ones_hi = find_ones(hi)
        if ones_hi == -1:
            hi-=1
        else:
            ans = min(ans, ones_hi, ones_lo)
            lo+=1
            hi-=1
    return int(ans)
