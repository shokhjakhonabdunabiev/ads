"""
Given an integer array nums, return an array answer such that answer[i]
is equal to the product of all the elements of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

You must write an algorithm that runs in O(n) time and without using the division operation.

Example 1:
    Input: nums = [1,2,3,4]
    Output: [24,12,8,6]

Example 2:
    Input: nums = [-1,1,0,-3,3]
    Output: [0,0,9,0,0]

Constraints:
    2 <= nums.length <= 105
    -30 <= nums[i] <= 30
    The input is generated such that answer[i] is guaranteed to fit in a 32-bit integer.

Follow up: Can you solve the problem in O(1) extra space complexity? (The output array does not count as extra space for space complexity analysis.)
"""


class Solution:
    def productExceptSelf_bruteForce(self, nums: list[int]) -> list[int]:
        """
        Time complexity: O(n^2)
        Space complexity: O(1), O(n) for the output array
        """
        n = len(nums)
        res = [0] * n
        for i in range(n):
            prod = 1
            for j in range(n):
                if i == j:
                    continue
                prod *= nums[j]
            res[i] = prod
        return res

    def productExceptSelf_prefixSuffix(self, nums: list[int]) -> list[int]:
        """
        Time complexity: O(n)
        Space complexity: O(n)
        """
        n = len(nums)
        res = [0] * n
        prefix = [0] * n
        suffix = [0] * n
        prefix[0] = suffix[n - 1] = 1
        for i in range(1, n):
            prefix[i] = nums[i - 1] * prefix[i - 1]
        for i in range(n - 2, -1, -1):
            suffix[i] = nums[i + 1] * suffix[i + 1]
        for i in range(n):
            res[i] = prefix[i] * suffix[i]
        return res

    def productExceptSelf(self, nums: list[int]) -> list[int]:
        """
        Time complexity: O(n)
        Space complexity: O(1), O(n) for the output array
        """
        res = [1] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
        return res


if __name__ == "__main__":
    s = Solution()

    test_cases = [([1, 2, 3, 4], [24, 12, 8, 6]), ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0])]

    for input, expected in test_cases:
        actual = s.productExceptSelf(input)
        assert actual == expected, (
            f"productExceptSelf({input}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
