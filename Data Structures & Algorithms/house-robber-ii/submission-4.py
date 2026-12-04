class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(self.helper(nums[1:]), self.helper(nums[:-1]), nums[0])

    def helper(self, nums):
        rob1, rob2 = 0, 0
        for i in range(len(nums) - 1, -1, -1):
            temp = max(nums[i] + rob2, rob1)
            rob2 = rob1
            rob1 = temp
        
        return rob1