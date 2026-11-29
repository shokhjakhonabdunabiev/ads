"""
Given an array of strings strs, group the anagrams together.
You can return the answer in any order.

Example 1:
    Input: strs = ["eat","tea","tan","ate","nat","bat"]
    Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
    Explanation:
        There is no string in strs that can be rearranged to form "bat".
        The strings "nat" and "tan" are anagrams as they can be rearranged to form each other.
        The strings "ate", "eat", and "tea" are anagrams as they can be rearranged to form each other.

Example 2:
    Input: strs = [""]
    Output: [[""]]

Example 3:
    Input: strs = ["a"]
    Output: [["a"]]

Constraints:
    1 <= strs.length <= 104
    0 <= strs[i].length <= 100
    strs[i] consists of lowercase English letters.
"""

from collections import defaultdict


class Solution:
    def groupAnagrams_sorting(self, strs: list[str]) -> list[list[str]]:
        """
        Time complexity: O(m*n*log(n))
        Space complexity: O(m*n)
        Where m is the number of strings and n is the length of the longest string
        """
        anagrams = defaultdict(list)
        for s in strs:
            sorted_s = "".join(sorted(s))
            anagrams[sorted_s].append(s)
        return list(anagrams.values())

    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """
        Time complexity: O(m*n)
        Space complexity: O(m*n)
        Where m is the number of strings and n is the length of the longest string
        """
        anagrams = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for ch in s:
                count[ord(ch) - ord("a")] += 1
            anagrams[tuple(count)].append(s)
        return list(anagrams.values())


if __name__ == "__main__":
    s = Solution()

    test_cases = [
        (
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]],
        ),
        ([""], [[""]]),
        (["a"], [["a"]]),
    ]

    for input, expected in test_cases:
        actual = s.groupAnagrams(input)
        assert actual == expected, (
            f"groupAnagrams({input}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
