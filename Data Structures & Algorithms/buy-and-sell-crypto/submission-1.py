class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_left = prices.copy()
        for i, p in enumerate(prices):
            if i > 0 and p > min_left[i - 1]:
                min_left[i] = min_left[i - 1]
        res = 0
        # print(min_left)
        for i in range(len(prices)):
            # print(prices[i], min_left[i])
            res = max(res, prices[i] - min_left[i])
        return res