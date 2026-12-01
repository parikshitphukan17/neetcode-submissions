class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        M,N = len(s),len(t)
        if M<N:
            return 0
        res = 0
        dp = {}
        def dfs(i,j):
            if j==N:
                return 1
            if i==M:
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            if s[i] == t[j]:
                dp[(i,j)] = dfs(i+1,j+1) + dfs(i+1,j)
            else:
                dp[(i,j)] = dfs(i+1,j)
            return dp[(i,j)]
        return dfs(0,0)

        #                 i
        # c   a   a   a   t
        #         j
        # c   a   t

        # if i==j
        # dfs(i+1,j+1) dfs(i+1,j)

        # if i!=j
        # dfs(i+1,j)
        