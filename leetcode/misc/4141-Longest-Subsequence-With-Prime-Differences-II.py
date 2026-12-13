class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n=len(nums)
        limit=max(nums)-min(nums)
        prime=[True]*(limit+1)
        prime[0]=False
        if limit>=1:
            prime[1]=False
        for i in range(2,int(limit**0.5)+1):
            if prime[i]:
                for j in range(i*i,limit+1,i):
                    prime[j]=False
        dp=[1]*n
        for i in range(n):
            for j in range(i):
                diff=abs(nums[i]-nums[j])
                if prime[diff]:
                    dp[i]=max(dp[i],dp[j]+1)
        return max(dp)
        