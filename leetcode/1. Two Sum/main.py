"""
You are given an array of integers nums and an integer target,
return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution,
and you may not use the same element twice.

You can return the answer in any order.

Example 1:
    Input: nums = [2,7,11,15], target = 9
    Output: [0,1]
    Explanation:
        The sum of nums[0] and nums[1] is 2 + 7 = 9, which equals the target. Therefore, the indices [0, 1] are returned.

Example 2:
    Input: nums = [3,2,4], target = 6
    Output: [1,2]
    Explanation:
        The sum of nums[1] and nums[2] is 2 + 4 = 6, which equals the target. Therefore, the indices [1, 2] are returned.

Example 3:
    Input: nums = [3,3], target = 6
    Output: [0,1]
    Explanation:
        The sum of nums[0] and nums[1] is 3 + 3 = 6, which equals the target. Therefore, the indices [0, 1] are returned.

Constraints:
    2 <= nums.length <= 104
    -109 <= nums[i] <= 109
    -109 <= target <= 109
    Only one valid answer exists.


Follow-up: Can you come up with an algorithm that is less than O(n2) time complexity?
"""


class Solution:
    def twoSum_bruteForce(self, nums: list[int], target: int) -> list[int]:
        """
        Time complexity: O(n^2)
        Space complexity: O(1)
        """
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []

    def twoSum_sorting(self, nums: list[int], target: int) -> list[int]:
        """
        Two pointers.

        Time complexity: O(n*log(n))
        Space complexity: O(n)
        """
        index_map = []
        for i, num in enumerate(nums):
            index_map.append((num, i))
        index_map.sort()
        l, r = 0, len(nums) - 1
        while l < r:
            s = index_map[l][0] + index_map[r][0]
            if s == target:
                return [
                    min(index_map[l][1], index_map[r][1]),
                    max(index_map[l][1], index_map[r][1]),
                ]
            elif s < target:
                l += 1
            else:
                r -= 1
        return []

    def twoSum_onePass(self, nums: list[int], target: int) -> list[int]:
        """
        Time complexity: O(n)
        Space complexity: O(n)
        """
        indices = {}
        for i, num in enumerate(nums):
            indices[num] = i
        for i, num in enumerate(nums):
            diff = target - num
            if diff in indices and indices[diff] != i:
                return [i, indices[diff]]
        return []

    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """
        Time complexity: O(n)
        Space complexity: O(n)
        """
        prevMap = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in prevMap:
                return [prevMap[diff], i]
            prevMap[num] = i
        return []


if __name__ == "__main__":
    s = Solution()

    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
    ]

    for nums, target, expected in test_cases:
        actual = s.twoSum(nums, target)
        assert actual == expected, (
            f"twoSum({nums}, {target}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
