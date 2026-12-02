class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        seq=set(nums)
        max_length=0
       
        for num in nums:
            if num-1 not in seq:
                cur=num
                length=1
                while cur+1 in seq:
                    seq.remove(cur+1)
                    length+=1
                    cur+=1
                max_length=max(max_length,length)
        return max_length


        
        