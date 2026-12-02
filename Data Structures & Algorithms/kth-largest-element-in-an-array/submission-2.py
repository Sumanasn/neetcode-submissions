class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k=len(nums)-k

        def qselect(l,r):
            pivot,p=nums[r],l
            for i in range(l,r):
                if nums[i]<=pivot:
                    nums[i],nums[p]=nums[p],nums[i]
                    p+=1
            nums[p],nums[r]=nums[r],nums[p]

            if p<k:
                return qselect(p+1,r)
            elif p>k:
                return qselect(l,p-1)
            else:
                return nums[p]
        return qselect(0,len(nums)-1)

        