class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        
        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        for i in range(len(nums)):
            newDP = set()

            for num in dp:
                if target == num + nums[i]:
                    return True
                
                newDP.add(num + nums[i])
                newDP.add(num)
            
            dp = newDP
        
        return False
