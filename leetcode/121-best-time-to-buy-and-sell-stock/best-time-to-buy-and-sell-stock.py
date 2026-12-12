class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        mini=prices[0]
        maximum=0
        for i in range(1,len(prices)):
            p=prices[i]-mini
            maximum=max(p,maximum)

            mini=min(prices[i],mini)

          
        return maximum

        