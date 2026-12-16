
def search(nums, target):

    low, high = 0, len(nums) - 1

    # Repeat while the search range is not empty
    while low <= high:

        # Find the middle index
        mid = (low + high) // 2

        # If target is found
        if nums[mid] == target:
            return mid

        # If target is greater, search right side
        elif nums[mid] < target:
            low = mid + 1

        # If target is smaller, search left side
        else:
            high = mid - 1

    # Target not found
    return -1


print(search([-1, 0, 3, 5, 9, 12], 9))
print(search([-1, 0, 3, 5, 9, 12], 2))
