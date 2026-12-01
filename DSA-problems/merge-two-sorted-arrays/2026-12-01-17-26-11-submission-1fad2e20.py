# Managed by BeyondCTCI one-way sync (force-pushed). Manual edits are not reconciled and may be overwritten by future syncs.
def merge(arr1, arr2):
    M, N = len(arr1), len(arr2)
    arr3 = []
    i, j = 0,0
    while i < M and j < N:
        if arr1[i] <= arr2[j]:
            arr3.append(arr1[i])
            i+=1
        else:
            arr3.append(arr2[j])
            j+=1
    while i < M:
        arr3.append(arr1[i])
        i+=1
    while j < N:
        arr3.append(arr2[j])
        j+=1
    
    return arr3
