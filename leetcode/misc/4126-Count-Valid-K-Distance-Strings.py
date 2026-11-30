class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        mod=10**9+7
        a=pow(26,k,mod)
        b=pow(25,n-k,mod)
        return (a*b)%mod