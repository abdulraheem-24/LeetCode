class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum = float("-inf")
        sub_sum = 0
        for i in range(len(nums)):
            if sub_sum + nums[i] < nums[i]:
                sub_sum = nums[i]
            else:
                sub_sum += nums[i]
            max_sum = max(max_sum, sub_sum)
        return max_sum
            