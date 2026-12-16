class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        res = []
        for curS,curE in intervals:
            if not res:
                res.append([curS,curE])
                continue
            prevS,prevE = res[-1]
            if curS<=prevE:
                res.pop(-1)
                res.append([min(prevS,curS),max(prevE,curE)])
                continue
            else:
                res.append([curS,curE])
        return res





           
        