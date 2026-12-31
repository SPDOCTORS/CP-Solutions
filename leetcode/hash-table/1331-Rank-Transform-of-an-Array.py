class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        unique=sorted(set(arr))
        rank={}
        for i,element in enumerate(unique):
            rank[element]=i+1
        ans=[]
        for num in arr:
            ans.append(rank[num])
        return ans
        