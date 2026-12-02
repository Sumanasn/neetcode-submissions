class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq={}
        li=set()
        for i in range(len(nums)):
            if nums[i] in freq:
                freq[nums[i]]+=1
            else:
                freq[nums[i]]=1
            if freq[nums[i]]>len(nums)//3:
                li.add(nums[i])
        return list(li)
        