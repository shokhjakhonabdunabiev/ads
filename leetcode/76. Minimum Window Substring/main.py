"""
Given two strings s and t of lengths m and n respectively,
return the minimum window substring of s such that every
character in t (including duplicates) is included in the
window. If there is no such substring, return the empty
string "".

The testcases will be generated such that the answer is
unique.

Example 1:
    Input: s = "ADOBECODEBANC", t = "ABC"
    Output: "BANC"
    Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.

Example 2:
    Input: s = "a", t = "a"
    Output: "a"
    Explanation: The entire string s is the minimum window.

Example 3:
    Input: s = "a", t = "aa"
    Output: ""
    Explanation: Both 'a's from t must be included in the window.
        Since the largest window of s only has one 'a', return empty string.

Constraints:
    m == s.length
    n == t.length
    1 <= m, n <= 105
    s and t consist of uppercase and lowercase English letters.

Follow up: Could you find an algorithm that runs in O(m + n) time?
"""

from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        Time complexity: O(n+m)
        Space complexity: O(k)
        Where n is the length of the string s, m is the length of the string t, and k is the total
        number of unique characters in s and t.
        """
        if t == "":
            return ""
        count_t, window = Counter(t), Counter()
        have, need = 0, len(count_t)
        res, res_len = [-1, -1], float("inf")
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] += 1
            if c in count_t and window[c] == count_t[c]:
                have += 1
            while have == need:
                if (r - l + 1) < res_len:
                    res = [l, r]
                    res_len = r - l + 1
                window[s[l]] -= 1
                if s[l] in count_t and window[s[l]] < count_t[s[l]]:
                    have -= 1
                l += 1
        l, r = res
        return s[l : r + 1] if res_len != float("inf") else ""


if __name__ == "__main__":
    sol = Solution()

    test_cases = [("ADOBECODEBANC", "ABC", "BANC"), ("a", "a", "a"), ("a", "aa", "")]

    for s, t, expected in test_cases:
        actual = sol.minWindow(s, t)
        assert actual == expected, (
            f"minWindow({s}, {t}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
