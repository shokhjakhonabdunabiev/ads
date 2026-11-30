"""
You are given a string s and an integer k. You can choose any character
of the string and change it to any other uppercase English character.
You can perform this operation at most k times.

Return the length of the longest substring containing the same letter
you can get after performing the above operations.

Example 1:
    Input: s = "ABAB", k = 2
    Output: 4
    Explanation: Replace the two 'A's with two 'B's or vice versa.

Example 2:
    Input: s = "AABABBA", k = 1
    Output: 4
    Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
        The substring "BBBB" has the longest repeating letters, which is 4.
        There may exists other ways to achieve this answer too.

Constraints:
    1 <= s.length <= 105
    s consists of only uppercase English letters.
    0 <= k <= s.length
"""

from collections import defaultdict


class Solution:
    def characterReplacement_slidingWindow(self, s: str, k: int) -> int:
        """
        Time complexity: O(m*n)
        Space complexity: O(m)
        Where n is the length of the string and m is the total number of unique characters in the string.
        """
        res = 0
        char_set = set(s)
        for c in char_set:
            count = l = 0
            for r in range(len(s)):
                if s[r] == c:
                    count += 1
                while (r - l + 1) - count > k:
                    if s[l] == c:
                        count -= 1
                    l += 1
                res = max(res, r - l + 1)
        return res

    def characterReplacement(self, s: str, k: int) -> int:
        """
        Time complexity: O(n)
        Space complexity: O(m)
        Where n is the length of the string and m is the total number of unique characters in the string.
        """
        count = defaultdict(int)
        res = 0
        l = 0
        max_freq = 0
        for r in range(len(s)):
            count[s[r]] += 1
            max_freq = max(max_freq, count[s[r]])
            while (r - l + 1) - max_freq > k:
                count[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res


if __name__ == "__main__":
    sol = Solution()

    test_cases = [("ABAB", 2, 4), ("AABABBA", 1, 4)]

    for s, k, expected in test_cases:
        actual = sol.characterReplacement(s, k)
        assert actual == expected, (
            f"characterReplacement({s}, {k}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
