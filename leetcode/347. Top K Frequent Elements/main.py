"""
Given an integer array nums and an integer k, return the k most frequent elements.
You may return the answer in any order.

Example 1:
    Input: nums = [1,1,1,2,2,3], k = 2
    Output: [1,2]

Example 2:
    Input: nums = [1], k = 1
    Output: [1]

Example 3:
    Input: nums = [1,2,1,2,1,2,3,1,3,2], k = 2
    Output: [1,2]

Constraints:
    1 <= nums.length <= 105
    -104 <= nums[i] <= 104
    k is in the range [1, the number of unique elements in the array].
    It is guaranteed that the answer is unique.

Follow up: Your algorithm's time complexity must be better than O(n log n), where n is the array's size.
"""

import heapq
from collections import Counter


class Solution:
    def topKFrequent_sorting(self, nums: list[int], k: int) -> list[int]:
        """
        Time complexity: O(n*log(n))
        Space complexity: O(n)
        """
        count = Counter(nums)
        arr = []
        for num, cnt in count.items():
            arr.append((cnt, num))
        arr.sort()
        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
        return res

    def topKFrequent_heap(self, nums: list[int], k: int) -> list[int]:
        """
        Time complexity: O(n*log(k))
        Space complexity: O(n+k)
        Where n is the length of the array and k is the number of top frequent elements.
        """
        count = Counter(nums)
        heap = []
        for num, cnt in count.items():
            heapq.heappush(heap, (cnt, num))
            if len(heap) > k:
                heapq.heappop(heap)
        return [heapq.heappop(heap)[1] for _ in range(k)]

    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        """
        Time complexity: O(n)
        Space complexity: O(n)
        Where n is the length of the array and k is the number of top frequent elements.
        """
        count = Counter(nums)
        freq = [[] for i in range(len(nums) + 1)]
        for num, cnt in count.items():
            freq[cnt].append(num)
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
        return res


if __name__ == "__main__":
    s = Solution()

    test_cases = [
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([1], 1, [1]),
        ([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2, [1, 2]),
    ]

    for nums, k, expected in test_cases:
        actual = sorted(s.topKFrequent(nums, k))
        assert actual == expected, (
            f"topKFrequent({nums}, {k}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
