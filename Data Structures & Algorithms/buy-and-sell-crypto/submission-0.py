class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        minS=prices[0]
        for i in range(0,len(prices)):
            minS=min(minS,prices[i])
            profit=max(profit, prices[i]-minS)
        return profit


        