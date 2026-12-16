class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * (n + 1)
        robOne, robTwo = 0, 0

        for i in range(n - 1, -1, -1):
            dp[i] = max(nums[i] + robTwo, robOne)
            robTwo = robOne
            robOne = dp[i]
        
        return max(dp[0], dp[1])