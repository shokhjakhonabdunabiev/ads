"""
Given an unsorted array of integers nums,
return the length of the longest consecutive elements sequence.

You must write an algorithm that runs in O(n) time.

Example 1:
    Input: nums = [100,4,200,1,3,2]
    Output: 4
    Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.

Example 2:
    Input: nums = [0,3,7,2,5,8,4,6,0,1]
    Output: 9

Example 3:
    Input: nums = [1,0,1,2]
    Output: 3

Constraints:
    0 <= nums.length <= 105
    -109 <= nums[i] <= 109
"""

from collections import defaultdict


class UnionFind:
    def __init__(self) -> None:
        self.parent = {}
        self.rank = {}

    def add_node(self, node: int) -> None:
        if node not in self.parent:
            self.parent[node] = node
            self.rank[node] = 1

    def find(self, node: int) -> int:
        if node != self.parent[node]:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, node1: int, node2: int) -> int:
        if node1 not in self.parent or node2 not in self.parent:
            return 1
        parent1 = self.find(node1)
        parent2 = self.find(node2)
        if parent1 != parent2:
            self.parent[parent2] = parent1
            self.rank[parent1] += self.rank[parent2]
        return self.rank[parent1]


class Solution:
    def longestConsecutive_bruteForce(self, nums: list[int]) -> int:
        """
        Time complexity: O(n^2)
        Space complexity: O(n)
        """
        res = 0
        s = set(nums)
        for num in nums:
            streak, curr = 0, num
            while curr in s:
                streak += 1
                curr += 1
            res = max(res, streak)
        return res

    def longestConsecutive_sorting(self, nums: list[int]) -> int:
        """
        Time complexity: O(n*log(n))
        Space complexity: O(1) or O(n) depending on the sorting algorithm.
        """
        if not nums:
            return 0
        res = 0
        nums.sort()
        curr, streak = nums[0], 0
        i = 0
        while i < len(nums):
            if curr != nums[i]:
                curr = nums[i]
                streak = 0
            while i < len(nums) and nums[i] == curr:
                i += 1
            streak += 1
            curr += 1
            res = max(res, streak)
        return res

    def longestConsecutive(self, nums: list[int]) -> int:
        """
        Time complexity: O(n)
        Space complexity: O(n)
        """
        num_set = set(nums)
        res = 0
        for num in num_set:
            if (num - 1) not in num_set:
                length = 1
                while num + length in num_set:
                    length += 1
                res = max(res, length)
        return res

    def longestConsecutive_dict(self, nums: list[int]) -> int:
        """
        Time complexity: O(n)
        Space complexity: O(n)
        """
        mp = defaultdict(int)
        res = 0
        for num in nums:
            if not mp[num]:
                mp[num] = mp[num - 1] + mp[num + 1] + 1
                mp[num - mp[num - 1]] = mp[num]
                mp[num + mp[num + 1]] = mp[num]
                res = max(res, mp[num])
        return res

    def longestConsecutive_UnionFind(self, nums: list[int]) -> int:
        """
        Time complexity: O(n)
        Space complexity: O(n)
        """
        uf = UnionFind()
        res = 0
        for num in nums:
            uf.add_node(num)
            res = max(res, uf.union(num, num - 1), uf.union(num, num + 1))
        return res


if __name__ == "__main__":
    s = Solution()

    test_cases = [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([1, 0, 1, 2], 3),
    ]

    for input, expected in test_cases:
        actual = s.longestConsecutive(input)
        assert actual == expected, (
            f"longestConsecutive({input}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
