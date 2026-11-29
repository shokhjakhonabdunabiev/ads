"""
Given an integer array nums, return true if any value appears at
least twice in the array, and return false if every element is
distinct.

Example 1:
    Input: nums = [1,2,3,1]
    Output: true
    Explanation:
        The element 1 occurs at the indices 0 and 3.

Example 2:
    Input: nums = [1,2,3,4]
    Output: false
    Explanation:
        All elements are distinct.

Example 3:
    Input: nums = [1,1,1,3,3,4,3,2,4,2]
    Output: true

Constraints:
    1 <= nums.length <= 105
    -109 <= nums[i] <= 109
"""


class Solution:
    def containsDuplicate_bruteForce(self, nums: list[int]) -> bool:
        """
        Time complexity: O(n^2)
        Space complexity: O(1)
        """
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False

    def containsDuplicate_sorting(self, nums: list[int]) -> bool:
        """
        nums.sort() mutates the given list. sorted(list) can be used instead.
        Time complexity: O(n*log(n))
        Space complexity: O(1) or O(n), depending on the sorting algorithm
        """
        nums.sort()
        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                return True
        return False

    def containsDuplicate(self, nums: list[int]) -> bool:
        """
        Time complexity: O(n)
        Space complexity: O(1)
        """
        s = set()
        for num in nums:
            if num in s:
                return True
            s.add(num)
        return False

    def containsDuplicate_setLength(self, nums: list[int]) -> bool:
        """
        Time complexity: O(n)
        Space complexity: O(1)
        """
        return len(set(nums)) < len(nums)


if __name__ == "__main__":
    s = Solution()

    test_cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
    ]

    for input, expected in test_cases:
        actual = s.containsDuplicate(input)
        assert actual == expected, (
            f"containsDuplicate({input}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
