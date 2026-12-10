class Solution:
    def mincostToHireWorkers(self, quality: List[int], wage: List[int], k: int) -> float:
        res=float('inf')
        pairs=[]
        for i in range(len(wage)):
            pairs.append([wage[i]/quality[i],quality[i]])
        pairs.sort(key=lambda p:p[0])

        total_quality=0
        max_heap=[]

        for r,q in pairs:
            heapq.heappush(max_heap,-q)
            total_quality+=q

            if len(max_heap)>k:
                total_quality+=heapq.heappop(max_heap)
            
            if len(max_heap)==k:
                res=min(res,total_quality*r)

        return res
