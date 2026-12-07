class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0
        left, right = 0, 1
        if len(prices) <= 1:
            return 0
        while right < len(prices):
            if prices[left] < prices[right]:
                profit += prices[right] - prices[left]
                left = right
                right += 1
            else:
                right += 1
                left += 1
        return profit