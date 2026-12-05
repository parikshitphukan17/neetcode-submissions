class Solution:
    def canJump(self, nums: List[int]) -> bool:
        l=0
        r=0
        while l<=r:
            if r >= len(nums)-1:
                return True
            r = max(l+nums[l],r)
            l+=1

        return False