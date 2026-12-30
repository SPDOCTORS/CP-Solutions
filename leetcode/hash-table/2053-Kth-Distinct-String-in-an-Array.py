class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n=len(arr)
        for i in range(n):
            current_string=arr[i]
            count=0
            for j in range(n):
                if arr[j]==current_string:
                    count+=1
            if count==1:
                k-=1
                if k==0:
                    return current_string
        return ""
