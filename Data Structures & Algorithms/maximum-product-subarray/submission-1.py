class Solution:
    def maxProduct(self, nums: List[int]) -> int:        
        n = len(nums)
        dp = [float("-inf")] * (n + 1)
        dp[-1] = 1
        curMin = 1

        for i in range(n - 1, -1, -1):
            dp[i] = max(nums[i], nums[i] * dp[i + 1], nums[i] * curMin)
            curMin = min(nums[i], nums[i] * dp[i + 1], nums[i] * curMin)

        return max(dp[:-1])
