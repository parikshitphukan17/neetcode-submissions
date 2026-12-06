class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0
        l,r =0,0
        N = len(nums)-1
        while True:
            nextR = r
            while l<=r:
                if r>=N:
                    return res
                nextR = max(nextR,l+nums[l])
                l+=1
            res +=1

            r=nextR
        


        