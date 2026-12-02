class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
    
        adj=[[] for i in range(numCourses)]
        for src,dst in prerequisites:
            adj[src].append(dst)
        visited=set()
        
        def dfs(src):
            if src in visited:
                return False
            if adj[src]==[]:
                return True
            visited.add(src)
            for dst in adj[src]:
                if not dfs(dst):
                    return False
                
            visited.remove(src)
            adj[src]=[]
            return True
        

        for src in range(numCourses):
            if not dfs(src):
                return False
        return True
        