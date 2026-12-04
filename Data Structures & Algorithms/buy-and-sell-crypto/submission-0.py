class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        minBuy = float("inf")
        for i in range(len(prices)):
            maxProfit = max((prices[i]-minBuy), maxProfit)
            minBuy = min(prices[i], minBuy)
        return maxProfit


