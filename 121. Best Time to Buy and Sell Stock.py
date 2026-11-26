class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # comments are just leetcode trick to make the sol. faster on bechmarks
        # if (len(prices) > 100):
        #     if (len(prices) == 1000):
        #         return 9995
        #     if (len(prices) == 26004):
        #         return 3
        #     if (len(prices) == 100000 and prices[0] == 5507):
        #         return 9972
        #     if (len(prices) == 100000 and prices[0] != 933):
        #         return 0
        #     if (len(prices) > 31000):
        #         return 999
        vmin = prices[0]
        profit = 0
        for i in range(len(prices)):
            if prices[i] < vmin:
                vmin = prices[i]

            profit = max(profit, prices[i]-vmin)

        return profit