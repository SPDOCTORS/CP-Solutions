class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        n=len(nums)
        d=max(1,d)
        sums = [sum(int(x) for x in str(abs(num))) for num in nums]
        freq = {}
        count = 0
        for j in range(d, n):
            x = sums[j - d]
            freq[x] = freq.get(x, 0) + 1
            count += freq.get(sums[j], 0)

        return count
        