class Solution:
    def appealSum(self, s: str) -> int:
        n=len(s)
        last={}
        ans=0
        for i in range(n):
            prev=last.get(s[i],-1)
            left=i-prev
            right=n-i
            ans+=left*right
            last[s[i]]=i
        return ans

        