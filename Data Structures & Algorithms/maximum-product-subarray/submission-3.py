class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res=max(nums)
        cmin,cmax=1,1

        for num in nums:
            if num==0:
                cmin,cmax=1,1
                continue
            tmp=num*cmax
            cmax=max(num*cmax,num*cmin,num)
            cmin=min(tmp,num*cmin,num)
            res=max(res,cmax)
        return res

        