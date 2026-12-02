# [1, 1, 2, 2, 2, 4, 5, 5]
# [1, 2, 4, 5]

# input: sorted array
# output: sorted array with duplicates removed

def remove_duplicates(arr):
    i = 0

    for j in range(1, len(arr)):
        if arr[j] != arr[i]:
            i += 1
            arr[i] = arr[j]

    return arr[:i + 1]