class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        left = 0
        max_avg = float('-inf')
        s = 0
        for right in range(len(nums)):
            avg = 0
            s += nums[right]
            if right - left + 1 == k:
                avg = s / k
                max_avg = max(max_avg, avg)
                s -= nums[left]
                left += 1
            
        return max_avg