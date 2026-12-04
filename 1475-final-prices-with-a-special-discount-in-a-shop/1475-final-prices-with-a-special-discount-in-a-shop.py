class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        n = len(prices)
        ans = prices[:]
        for i in range(n):
            for j in range(i + 1, n):
                if prices[j] <= prices[i]:
                    ans[i] = prices[i] - prices[j]
                    break
        return ans
        