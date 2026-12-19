class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        memo = {}
        def max_money(n, money, s):
            if n < 0:
                return 0
            if (n, s) in memo:
                return memo[(n, s)]
            maximum = max(max_money(n-1, money, s), money[n] + max_money(n-2, money, s))
            memo[(n, s)] = maximum
            return maximum
        return max(max_money(len(nums)-2, nums[0:-1], "s1"), max_money(len(nums[1:])-1, nums[1:], "s2"))
