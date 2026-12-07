# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
def sort_colors(arr):
    lo, mid, hi = 0, 0, len(arr) - 1
    while mid <= hi:
        if arr[mid] == "R":
            arr[lo], arr[mid] = arr[mid], arr[lo]
            lo+=1
            mid+=1
        elif arr[mid] == "W":
            mid+=1
        else:
            arr[mid], arr[hi] = arr[hi], arr[mid]
            hi-=1
