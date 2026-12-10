# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
def count_pairs(arr, target):
    N = len(arr)    
    ans = 0
    hi = N - 1
    while hi > 0:
        lo = 0
        # lo, hi = i, N - 1    
        while lo < hi:
            curr_sum = arr[lo] + arr[hi]
            if curr_sum >= target:
                 ans+=1
            lo+=1
        hi-=1
    return ans