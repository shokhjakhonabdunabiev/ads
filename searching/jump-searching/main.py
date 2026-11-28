import math


def jump_search(arr, target):
    """
    Time complexity: O(sqrt(n))
    Space complexity: O(1)
    """
    n = len(arr)
    jump_by = math.floor(math.sqrt(n))
    i = jump_by
    while i < n and arr[i] <= target:
        i += jump_by

    start = max(0, i - jump_by)
    end = min(i, n)
    for j in range(start, end):
        if arr[j] == target:
            return j

    return None


if __name__ == "__main__":
    test_cases = [
        ([2, 3, 7, 8, 9], 7, 2),
        ([1, 4, 5], 5, 2),
        ([10, 20, 30, 40], 40, 3),
        ([2, 4, 4, 4, 9], 4, 2),
        ([1, 3, 5, 7], 2, None),
        ([], 123, None),
        ([123], 123, 0),
    ]

    for *input, expected in test_cases:
        actual = jump_search(*input)
        assert actual == expected, (
            f"jump_search({input}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
