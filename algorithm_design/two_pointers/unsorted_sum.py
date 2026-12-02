# Given an unsorted array determine if there are two numbers that add up to a specific target number. Return the indices of the two numbers if they exist, otherwise return None.

# input: unsorted array
# output: indices of the two numbers that add up to the target number | None

def unsorted_sum(arr, target):
    seen = {}

    # [2, 3, 4, 5, 6, 7, 8] => 14 (6 + 8)
    # seen -> {2: 0, 3: 1, 4: 2, 5: 3, 6: 4, 7: 5, 8: 6}
    # target -> 14 

    for i in range(len(arr)):
        complement = target - arr[i]
        if complement in seen:
            return seen[complement], i
        seen[arr[i]] = i

    return None