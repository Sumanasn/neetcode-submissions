class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        m,n=len(matrix),len(matrix[0])
        dp=[[0]*n for _ in range(m)]

        directions=[(1,0),(-1,0),(0,1),(0,-1)]

        def dfs(i,j):
            if dp[i][j]!=0:
                return dp[i][j]
            
            best=1

            for dx,dy in directions:
                x,y=i+dx,j+dy

                if x>=0 and x<m and y>=0 and y<n and matrix[x][y]>matrix[i][j]:
                    best=max(best,1+dfs(x,y))
            dp[i][j]=best        

            return best
        res=0

        for i in range(m):
            for j in range(n):
                res=max(res,dfs(i,j))
        return res
