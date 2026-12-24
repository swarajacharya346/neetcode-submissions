class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        best = 0

        for sell in range(len(prices)):
            if prices[sell] >= prices[buy]:
                best = max(best, prices[sell] - prices[buy])
            else:
                buy = sell

        return best