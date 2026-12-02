class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        if len(nums)==1:
            return nums[0]
        adj1,adj2=0,0

        for i in nums:
            temp=max(i+adj1,adj2)
            adj1=adj2
            adj2=temp
    
        return adj2
        
        