class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        pos = {}
        N = len(s)
        for i in range(N):
            pos[s[i]] = i
        l,r =0,0
        res =[]
        while l<len(s):
            r=pos[s[l]]
            i=l
            while i<=r:
                r=max(r,pos[s[i]])
                i+=1
            res.append(r-l+1)
            l=i
        return res
            


        


        # 0   1   2   3   4   5   6   7   8   9   10  11  12
        # x   y   x   x   y   z   b   z   b   b   i   s   l


        # x - 3
        # y- 4
        # while i<r:
        #     i++
        #     update r
        # l = r+1
