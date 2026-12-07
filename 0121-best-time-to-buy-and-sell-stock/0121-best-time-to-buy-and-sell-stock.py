class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        left, right = 0, 1
        if len(prices) <= 1:
            return 0
        while right < len(prices):
            if prices[left] < prices[right]:
                max_profit = max(max_profit, (prices[right]-prices[left]))
                right += 1
            else:
                left = right
                right += 1
        return max_profit
        