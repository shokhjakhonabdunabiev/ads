"""
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

An anagram is a word or phrase formed by rearranging the letters of a
different word or phrase, using all the original letters exactly once.

Example 1:
    Input: s = "anagram", t = "nagaram"
    Output: true

Example 2:
    Input: s = "rat", t = "car"
    Output: false

Constraints:
    1 <= s.length, t.length <= 5 * 104
    s and t consist of lowercase English letters.

Follow up: What if the inputs contain Unicode characters? How would you adapt your solution to such a case?
"""

from collections import Counter


class Solution:
    def isAnagram_sorting(self, s: str, t: str) -> bool:
        """
        Time complexity: O(n*log(n)), since we do the length comparison len(s) == len(t) == n
        Space complexity: O(1) or O(n), depending on the sorting algorithm
        """
        if len(s) != len(t):
            return False
        return sorted(s) == sorted(t)

    def isAnagram(self, s: str, t: str) -> bool:
        """
        Time complexity: O(n), since we do the length comparison len(s) == len(t) == n
        Space complexity: O(1), since we have at most 26 different characters
        """
        if len(s) != len(t):
            return False
        return Counter(s) == Counter(t)

    def isAnagram_array(self, s: str, t: str) -> bool:
        """
        Time complexity: O(n), since we do the length comparison len(s) == len(t) == n
        Space complexity: O(1), since we have at most 26 different characters
        """
        if len(s) != len(t):
            return False
        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord("a")] += 1
            count[ord(t[i]) - ord("a")] -= 1
        for val in count:
            if val != 0:
                return False
        return True


if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("jar", "jam", False),
        ("x", "x", True),
        ("blabla", "lablab", True),
    ]

    for s, t, expected in test_cases:
        actual = sol.isAnagram_array(s, t)
        assert actual == expected, (
            f"isAnagram({s}, {t}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
