# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
def remove_sandwiched_negatives(arr):
    if not arr:
        return 0
    N = len(arr)
    seen_pos = 0
    for i in range(N):
        #if the element is "not sandwiched" we want to keep this element!
        if not (0 < i < N - 1 and arr[i] < 0 and arr[i - 1] == arr[i + 1]):
            arr[seen_pos] = arr[i]
            seen_pos+=1
    print(arr)
    return seen_pos
