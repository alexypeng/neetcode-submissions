class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        minDp = [float('inf')] * n
        maxDp = [float('-inf')] * n

        res = minDp[-1] = maxDp[-1] = nums[-1]

        for i in range(n - 2, -1, -1):
            minDp[i] = min(minDp[i + 1] * nums[i], maxDp[i + 1] * nums[i], nums[i])
            maxDp[i] = max(minDp[i + 1] * nums[i], maxDp[i + 1] * nums[i], nums[i])

            res = max(res, maxDp[i])

        return res