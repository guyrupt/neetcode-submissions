class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_left = prices[0]
        res = 0
        for i, p in enumerate(prices):
            res = max(res, p - min_left)
            if i > 0 and p < min_left:
                min_left = p
       
        return res