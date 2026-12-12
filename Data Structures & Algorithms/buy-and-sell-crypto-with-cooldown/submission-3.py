class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}
        def helper(i: int, buying: bool) -> int:
            if i >= len(prices):
                return 0
            
            if (i, buying) in dp:
                return dp[(i, buying)]
            
            cooldown = helper(i + 1, buying)
            if buying:
                buy = helper(i + 1, not buying) - prices[i]
                res = max(buy, cooldown)
            else:
                sell = helper(i + 2, not buying) + prices[i]
                res = max(sell, cooldown)
            
            dp[(i, buying)] = res
            return res
        
        return helper(0, True)
        
