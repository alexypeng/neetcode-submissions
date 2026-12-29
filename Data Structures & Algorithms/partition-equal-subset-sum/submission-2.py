class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2:
            return False
        
        curSum = set([0])
        half = total / 2

        for num in nums:
            for i in range(len(curSum)):
                if curSum[i] + num == half:
                    return True
                if curSum[i] + num < half:
                    curSum.add(curSum[i] + num)
        
        return False