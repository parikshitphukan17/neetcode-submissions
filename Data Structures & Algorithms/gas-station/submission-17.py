class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(cost)>sum(gas):
            return -1
        cur =0
        res = -1
        for i in range(len(gas)):
            c = gas[i]-cost[i]
            if c>=0 and res==-1:
                res = i
            cur += c
            if cur<0:
                res =-1
                cur = 0
        return res

        # -2 -2   -2  3   3




        # -1  0   -1  3
        


        # -1  -1  1
        