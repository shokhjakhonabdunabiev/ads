"""
You are given an array prices where prices[i] is the
price of a given stock on the ith day.

You want to maximize your profit by choosing a single
day to buy one stock and choosing a different day in
the future to sell that stock.

Return the maximum profit you can achieve from this
transaction. If you cannot achieve any profit, return 0.

Example 1:
    Input: prices = [7,1,5,3,6,4]
    Output: 5
    Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
        Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.

Example 2:
    Input: prices = [7,6,4,3,1]
    Output: 0
    Explanation: In this case, no transactions are done and the max profit = 0.

Constraints:
    1 <= prices.length <= 105
    0 <= prices[i] <= 104
"""


class Solution:
    def maxProfit_bruteForce(self, prices: list[int]) -> int:
        """
        Time complexity: O(n^2)
        Space complexity: O(1)
        """
        res = 0
        for i in range(len(prices)):
            buy = prices[i]
            for j in range(i + 1, len(prices)):
                sell = prices[j]
                res = max(res, sell - buy)
        return res

    def maxProfit_twoPointers(self, prices: list[int]) -> int:
        """
        Time complexity: O(n)
        Space complexity: O(1)
        """
        max_profit = 0
        l = 0
        for r in range(len(prices)):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                max_profit = max(max_profit, profit)
            else:
                l = r
        return max_profit

    def maxProfit(self, prices: list[int]) -> int:
        """
        Time complexity: O(n)
        Space complexity: O(1)
        """
        max_profit = 0
        min_buy = prices[0]
        for sell in prices:
            max_profit = max(max_profit, sell - min_buy)
            min_buy = min(min_buy, sell)
        return max_profit


if __name__ == "__main__":
    s = Solution()

    test_cases = [([7, 1, 5, 3, 6, 4], 5), ([7, 6, 4, 3, 1], 0)]

    for input, expected in test_cases:
        actual = s.maxProfit(input)
        assert actual == expected, (
            f"maxProfit({input}) returned {actual}, expected {expected}"
        )

    print("All tests passed!")
