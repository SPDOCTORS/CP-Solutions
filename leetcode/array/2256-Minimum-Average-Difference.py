class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        total_sum=sum(nums)
        left_sum=0
        mini_diff=float('inf')
        result=0
        for i in range(n):
            left_sum+=nums[i]
            right_sum=total_sum-left_sum
            left_avg=left_sum//(i+1)
            right_count=n-i-1
            if right_count==0:
                right_avg=0
            else:
                right_avg=right_sum//right_count
            diff=abs(left_avg-right_avg)
            if diff<mini_diff:
                mini_diff=diff
                result=i
        return result

        