class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        M,N = len(word1),len(word2)
        dp =[0]*(N+1)
        for i in range(M,-1,-1):
            cur = [0]*(N+1)
            for j in range(N,-1,-1):
                if i==M:
                    cur[j] = N-j
                elif j==N:
                    cur[j] = M-i
                elif word1[i] == word2[j]:
                    cur[j] = dp[j+1]
                else:
                    cur[j] = 1+min(dp[j+1],cur[j+1],dp[j])
            dp = cur
        return dp[0]

        # def dfs(i,j):
        #     if i==M:
        #         return N-j
        #     if j==N:
        #         return M-i
        #     if (i,j) in dp:
        #         return dp[(i,j)]
        #     if word1[i] == word2[j]:
        #         dp[(i,j)] = dfs(i+1,j+1)
        #     else:
        #         dp[(i,j)] = 1+min(dfs(i+1,j+1),dfs(i,j+1),dfs(i+1,j))
        #     return dp[(i,j)]
        # return dfs(0,0)

            

    # adding word
    # i,j+1
    # delelte 
    # i,j+1
    # replace
    # i+1,j+1

    #    i=3
    # abcdef

    # abc

        