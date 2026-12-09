import heapq
class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        min_heap=[]
        cur_max=float('-inf')
        low,high=0,0
        min_diff=float('inf')

        for i in range(len(nums)):
            heapq.heappush(min_heap,(nums[i][0],i,0))
            if cur_max<nums[i][0]:
                cur_max=nums[i][0]
        while min_heap:
            val,list_ind,ele_ind=heapq.heappop(min_heap)
            if min_diff>cur_max-val:
                min_diff=cur_max-val
                low=val
                high=cur_max
            
            if ele_ind+1<len(nums[list_ind]):
                heapq.heappush(min_heap,(nums[list_ind][ele_ind+1],list_ind,ele_ind+1))
                if nums[list_ind][ele_ind+1]>cur_max:
                    cur_max=nums[list_ind][ele_ind+1]
            else:
                break
        return [low,high]
