class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2:
            return False
        
        curSum = 0
        half = total / 2

        for i in range(len(nums)-1, -1, -1):
            if curSum + nums[i] <= half:
                curSum += nums[i]
        return curSum == half