# Given a sorted array determine if there are two numbers that add up to a specific target number. Return the indices of the two numbers if they exist, otherwise return None.

# input: sorted array 
# output: indices of the two numbers that add up to the target number | None 

def two_sums(arr, target):

    i = 0
    j = len(arr) - 1

    # [2, 3, 4, 5, 6, 7, 8] => 14 (6 + 8)
    # left ->  10, 11, 12, 13, 14, 15
    # right ->  10, 9, 8, 7, 6, 5
    # target -> 14 

    while i < j:
        if arr[i] + arr[j] < target:
            i += 1
        elif arr[i] + arr[j] > target:
            j -= 1
        else:
            break 

    return i, j if arr[i] + arr[j] == target else None


if __name__ == "__main__":
    arr = [2, 3, 4, 5, 6, 7, 8]
    target = 14
    print(two_sums(arr, target)) # (4, 6)