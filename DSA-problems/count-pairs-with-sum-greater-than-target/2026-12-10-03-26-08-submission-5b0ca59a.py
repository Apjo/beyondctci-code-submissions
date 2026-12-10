# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
def count_pairs(arr, target):
    N = len(arr)    
    ans = 0
    lo, hi = 0, N - 1
    while lo < hi:
        curr_sum = arr[lo] + arr[hi]
        if curr_sum >= target:
            ans+=(hi - lo)
            hi-=1
        else:
            lo+=1
    return ans