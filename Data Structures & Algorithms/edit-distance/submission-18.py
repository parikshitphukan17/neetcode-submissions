class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        M,N = len(word1),len(word2)
        dp ={}
        def dfs(i,j):
            if i==M:
                return N-j
            if j==N:
                return M-i
            if (i,j) in dp:
                return dp[(i,j)]
            if word1[i] == word2[j]:
                dp[(i,j)] = dfs(i+1,j+1)
            else:
                dp[(i,j)] = 1+min(dfs(i+1,j+1),dfs(i,j+1),dfs(i+1,j))
            return dp[(i,j)]
        return dfs(0,0)

            

    # adding word
    # i,j+1
    # delelte 
    # i,j+1
    # replace
    # i+1,j+1

    #    i=3
    # abcdef

    # abc

        