class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        Rows, Cols=len(heights),len(heights[0])
        p,a=set(),set()

        def dfs(r,c,visit,prev):
            if ((r,c) in visit or r<0 or c<0 or r==Rows or c==Cols or heights[r][c]<prev):
                return
            visit.add((r,c))
            dfs(r+1,c,visit,heights[r][c])
            dfs(r-1,c,visit,heights[r][c])
            dfs(r,c+1,visit,heights[r][c])
            dfs(r,c-1,visit,heights[r][c])

        for c in range(Cols):
            dfs(0,c,p,heights[0][c])
            dfs(Rows-1,c,a,heights[Rows-1][c])
        
        for r in range(Rows):
            dfs(r,0,p,heights[r][0])
            dfs(r,Cols-1,a,heights[r][Cols-1])

        res = []
        for r in range(Rows):
            for c in range(Cols):
                if (r,c) in p and (r,c) in a:
                    res.append([r, c])
        return res

        
        