class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        if sum(nums) % 2:
            return False

        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        for i in range(n - 1, -1, -1):
            nextDP = set()
            for num in dp:
                if target == (nums[i] + num):
                    return True

                nextDP.add(nums[i] + num)
                nextDP.add(num)
            
            dp = nextDP
        
        return False
