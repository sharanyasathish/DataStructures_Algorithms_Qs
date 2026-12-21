class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r = 0,1
        maxP = 0

        while r < len(prices):
            if(prices[l]<prices[r]):
                pro = prices[r]-prices[l]
                maxP = max(maxP,pro)
            
            else:
                l=r
            r=r+1

        
        return maxP


        