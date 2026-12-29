class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        mini=prices[0]
        profit=0
        for i in range(1,len(prices)):
            if mini>prices[i]:
                mini=prices[i]
            elif prices[i]>mini:
                profit+=prices[i]-mini
                mini=prices[i]
        return profit
        