# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
def two_sum(arr):
    if not arr:
        return False
    N = len(arr)
    lo, hi = 0, N - 1
    while lo < hi:
        curr_sum = arr[lo] + arr[hi]
        if curr_sum == 0:
            return True
        elif curr_sum < 0:
            lo +=1
        else:
            hi-=1
    return False
