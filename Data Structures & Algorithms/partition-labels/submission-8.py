class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        pos = {}
        for i in range(len(s)):
            pos[s[i]] = i
        res = []
        
        l,r =0,0
        while l<len(s):
            r = pos[s[l]]
            i = l
            while i<=r:
                r = max(r,pos[s[i]])
                i+=1
            res.append(r-l+1)
            l = i
        return res

     
        