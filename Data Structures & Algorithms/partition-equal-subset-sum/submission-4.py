class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2:
            return False
        
        curSum = [0]
        half = total // 2

        for num in nums:
            for i in range(len(curSum)):
                if curSum[i] + num == half:
                    return True
                if curSum[i] + num < half and curSum[i] + num not in curSum:
                    curSum.append(curSum[i] + num)
        
        return False