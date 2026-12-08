# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
# Wrong Answer: Submission produced output that did not match the expected output.
def remove_sandwiched_negatives(arr):
    if not arr:
        return 0
    N = len(arr)
    seen_neg, seen_pos = 0,0
    for i in range(N):
        if i > 0 and i + 1 < N and arr[i] < 0 and arr[i - 1] == arr[i + 1]:
            seen_neg+=1
            N-=1
        else:
            arr[seen_pos] = arr[seen_neg]
            seen_pos+=1
            seen_neg+=1
    print(arr)
    return N
