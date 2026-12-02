class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        Rows,Cols=len(grid),len(grid[0])
        dp=[float('inf')]*(Cols+1)
        dp[Cols-1]=0

        for r in range(Rows-1,-1,-1):
            for c in range(Cols-1,-1,-1):
                dp[c]=grid[r][c]+min(dp[c],dp[c+1])
        return dp[0]
        