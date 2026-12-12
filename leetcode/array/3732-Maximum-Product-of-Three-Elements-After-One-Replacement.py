class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a=[abs(x) for x in nums]
        a.sort()
        return a[-1]*a[-2]*100000