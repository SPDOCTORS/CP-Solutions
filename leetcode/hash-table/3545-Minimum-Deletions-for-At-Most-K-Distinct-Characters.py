from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt=sorted(Counter(s).values())
        d=len(cnt)
        return sum(cnt[:d-k]) if d>k else 0