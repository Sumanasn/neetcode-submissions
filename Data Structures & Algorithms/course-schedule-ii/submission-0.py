class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj=[[] for i in range(numCourses)]
        for src,dst in prerequisites:
            adj[src].append(dst)
        cycle,visited=set(),set()
        res=[]
        
        def dfs(src):
            if src in cycle:
                return False
            if src in visited:
                return True
            cycle.add(src)
            for dst in adj[src]:
                if not dfs(dst):
                    return False
            cycle.remove(src)      
            visited.add(src)
            res.append(src)
            return True
        

        for src in range(numCourses):
            if not dfs(src):
                return []
        return res
        
        