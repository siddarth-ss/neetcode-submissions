class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        out=0

        buy = prices[0]
        for p in prices[1:]:
            buy = min(buy,p)
            out = max(out, p-buy)
            

        return out