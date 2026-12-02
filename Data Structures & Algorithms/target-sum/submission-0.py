class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total=sum(nums)
        if (total+target)%2!=0 or total<abs(target):
            return 0
        P=(total+target)//2
        n=len(nums)
        dp=[[0]*(P+1) for _  in range(n+1)]
        for i in range(n+1):
            dp[i][0]=1

        for i in range(1,n+1):
            num=nums[i-1]
            for j in range(P+1):
                dp[i][j]=dp[i-1][j]
                if j>=num:
                    dp[i][j]+=dp[i-1][j-num]

        return dp[n][P]        