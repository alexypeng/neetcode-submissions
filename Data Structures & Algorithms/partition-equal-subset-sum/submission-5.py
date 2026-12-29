class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2:
            return False
        
        curSum = set([0])
        half = total // 2

        for num in nums:
            for s in curSum.copy():
                if s + num == half:
                    return True
                if s + num < half:
                    curSum.add(s + num)
        
        return False