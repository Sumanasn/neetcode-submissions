class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        if len(nums)==1:
            return nums[0]

        last, prev=nums[0],0
        for i in range(1,len(nums)):
            temp=max(prev+nums[i],last)
            last,prev=temp,last
        return last
        