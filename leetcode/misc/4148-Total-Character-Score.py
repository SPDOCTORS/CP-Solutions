class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        ans=0
        cnt=Counter(word)
        for ch,limit in zip(chars,limits):
            ans+=min(cnt[ch],limit)
        return ans
        