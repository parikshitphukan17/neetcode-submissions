class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = -10001
        prev = 0
        cur = 0
        for n in nums:
            cur = max(n,prev+n)
            res = max(res,cur)
            prev = max(0,cur)
        return res
        