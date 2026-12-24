
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = float('inf')
        best = 0

        for p in prices:
            if p < buy:
                buy = p
            elif p - buy > best:
                best = p - buy

        return best
