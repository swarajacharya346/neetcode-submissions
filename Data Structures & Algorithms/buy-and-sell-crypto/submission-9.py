
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        profit = 0

        for p in prices:
            diff = p - buy
            if diff > profit:
                profit = diff
            elif diff < 0:
                buy = p

        return profit
