class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        min_size = float('inf')
        left = 0
        right = 0
        s = 0
        while right < len(nums):
            s += nums[right]
            while s >= target:
                min_size = min(min_size, right - left + 1)
                s -= nums[left]
                left += 1
            right += 1
        return min_size if min_size != float('inf') else 0