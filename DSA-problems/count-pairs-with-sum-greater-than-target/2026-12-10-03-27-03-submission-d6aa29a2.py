# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
def count_pairs(arr, target):
    N = len(arr)    
    ans = 0
    lo, hi = 0, N - 1
    while lo < hi:
        curr_sum = arr[lo] + arr[hi]
        #once we find a sum that matches critera, we fix left since all numbers between lo to hi - 1 will satisfy the constraint as the array is sorted, so we move the hi to the left.Else, move lo towards the higher region
        if curr_sum >= target:
            ans+=(hi - lo)
            hi-=1
        else:
            lo+=1
    return ans