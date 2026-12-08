class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        
        n = len(nums)
        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        for i in range(n - 1):
            nextDP = set()
            for num in dp:
                if target == (nums[i] + num):
                    return True
                
                nextDP.add(nums[i] + num)
                nextDP.add(num)
            
            dp = nextDP
        
        return False
