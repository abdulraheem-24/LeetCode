class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) <= 2:
            return max(nums)
        def rob_house(l, r):
            ans = 0
            last1 = last2 = last3 = 0
            for i in range(l, r + 1):
                ans = max(ans, nums[i]+last2, nums[i]+last3)
                last1, last2, last3 = max(nums[i]+last2, nums[i]+last3), last1, last2
            return ans
        return max(rob_house(0, len(nums)-2), rob_house(1, len(nums)-1))