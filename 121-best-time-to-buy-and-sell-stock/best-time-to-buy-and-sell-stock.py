class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        n=len(prices)
        mini=prices[0]
        maxprofit=0
        profit=0
        for i in range(n):
            profit=prices[i]-mini
            maxprofit=max(profit,maxprofit)
            mini=min(mini,prices[i])

        return maxprofit    