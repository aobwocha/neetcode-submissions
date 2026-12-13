class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False

        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        for i in range(len(nums)):
            nextDP = set()
            for num in dp:
                if num + nums[i] == target:
                    return True
                
                nextDP.add(num + nums[i])
                nextDP.add(num)
            
            dp = nextDP
        
        return False
