class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.helper(nums[1:]), self.helper(nums[:-1]))
    
    def helper(self, nums: List[int]) -> int:
        n = len(nums)
        one, two = 0, 0

        for i in range(n - 1, -1, -1):
            temp = max(nums[i] + two, one)
            two = one
            one = temp
        
        return one