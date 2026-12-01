class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        dp = {}
        M,N = len(matrix),len(matrix[0])
        dir = [[0,1],[1,0],[-1,0],[0,-1]]
        def dfs(i,j):
            if (i,j) in dp:
                return dp[(i,j)]
            cur = 1
            nei =0
            for dx,dy in dir:
                x,y = i+dx,j+dy
                if x<0 or y<0 or x==M or y==N or matrix[i][j]>=matrix[x][y]:
                    continue
                nei = max(nei,dfs(x,y))
            cur+=nei
            dp[(i,j)] = cur
            return cur
        res =0
        for i in range(M):
            for j in range(N):
                res = max(res,dfs(i,j))
        return res

            

        