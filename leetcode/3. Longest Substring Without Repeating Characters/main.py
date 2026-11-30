"""
Given a string s, find the length of the longest substring without duplicate characters.

Example 1:
    Input: s = "abcabcbb"
    Output: 3
    Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.

Example 2:
    Input: s = "bbbbb"
    Output: 1
    Explanation: The answer is "b", with the length of 1.

Example 3:
    Input: s = "pwwkew"
    Output: 3
    Explanation: The answer is "wke", with the length of 3.
        Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.

Constraints:
    0 <= s.length <= 105
    s consists of English letters, digits, symbols and spaces.
"""


class Solution:
    def lengthOfLongestSubstring_slidingWindow(self, s: str) -> int:
        """
        Time complexity: O(n)
        Space complexity: O(m)
        Where n is the length of the sting and m is the total number of unique characters in the string.
        """
        res = 0
        seen = set()
        l = 0
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            res = max(res, r - l + 1)
        return res

    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        Time complexity: O(n)
        Space complexity: O(m)
        Where n is the length of the sting and m is the total number of unique characters in the string.
        """
        res = 0
        indices_map = {}
        l = 0
        for r in range(len(s)):
            if s[r] in indices_map:
                l = max(indices_map[s[r]] + 1, l)
            indices_map[s[r]] = r
            res = max(res, r - l + 1)
        return res


if __name__ == "__main__":
    s = Solution()

    test_cases = [("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3)]

    for input, expected in test_cases:
        actual = s.lengthOfLongestSubstring(input)
        assert actual == expected, (
            f"lengthOfLongestSubstring({input}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
