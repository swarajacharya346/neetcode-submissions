
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        best = 0
        i = 1
        n = len(prices)

        while i < n:
            price = prices[i]

            if price < buy:
                buy = price
            else:
                profit = price - buy
                if profit > best:
                    best = profit

            i += 1

        return best
