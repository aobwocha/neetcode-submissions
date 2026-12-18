class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}
        def helper(i, buying):
            if i >= len(prices):
                return 0
            
            if (i, buying) in dp:
                return dp[(i, buying)]
            
            skip_today = helper(i + 1, buying)
            if buying:
                buy_today = helper(i + 1, not buying) - prices[i]
                res = max(buy_today, skip_today)
            else:
                sell_today = helper(i + 2, not buying) + prices[i]
                res = max(sell_today, skip_today)

            dp[(i, buying)] = res
            return res
        
        return helper(0, True)
