class Solution {
    public int maxProfit(int[] prices) {

        int l = 0;
        int r = 1;
        int maxP = 0;

        while( r < prices.length) {
            
            if (prices[l] < prices[r]){
                int pro = prices[r] - prices[l];
                maxP = Math.max(maxP,pro);
            }

            else {
                l = r;

            }
            r = r+1;
        }
        return maxP;
        
    }
}
