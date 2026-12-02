class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0],self.hr(nums[1:]),self.hr(nums[:-1]))
    
    def hr(self, nums):
        adj1,adj2=0,0
        for i in nums:
            temp=max(i+adj1,adj2)
            adj1=adj2
            adj2=temp
    
        return adj2
        
        