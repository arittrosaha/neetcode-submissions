class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        findMin = float("inf")
        maxProfit = 0
        for price in prices:
            if price < findMin:
                findMin = price
            elif price - findMin > maxProfit:
                maxProfit = price - findMin
        return maxProfit