# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
def sort_colors(arr):
    '''
    1. When mid sees a 1: mid leaves it where it is and moves forward (mid += 1). That element now sits in the low .. mid - 1 zone, and we know for a fact it's a 1.
2. When mid sees a 0: mid swaps arr[low] with arr[mid]. Since low always points to the first element of the 1s zone (unless low == mid, where it swaps with itself), arr[low] is guaranteed to be a 1. After the swap, the 0 moves into the 0s zone (low += 1), and the 1 moves to mid, which we immediately step past (mid += 1).
3. When mid sees a 2: mid swaps with high and does not move mid forward. The low .. mid - 1 zone isn't touched at all.
Because mid only ever advances after confirming an element is 0 or 1, nothing behind mid is ever unknown. Running a loop from low to high would mean re-scanning all the 1s that mid already checked and left behind.
    '''
    r,w,b = 0, 0, len(arr) - 1
    while w <= b:
        if arr[w] == "R":
            arr[r], arr[w] = arr[w], arr[r]
            r+=1
            w+=1
        elif arr[w] == "W":
            w+=1
        else:
            arr[w], arr[b] = arr[b], arr[w]
            b-=1
