class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(intervals)):
            curS, curE = intervals[i]
            if newInterval[0]>curE:
                res.append(intervals[i])
            elif newInterval[1]<curS:
                res.append(newInterval)
                res += intervals[i:]
                return res
            else:
                newInterval = [min(newInterval[0],curS),max(newInterval[1],curE)]
        res.append(newInterval)
        return res



        # [2,5]
        
        # if s>cur e
        #  insert cur
        # if e<cur e
        #  merge
        # else 
        #     insert 2nd then insert rest


        # [1,3].  [4,7].  [8,9]

        