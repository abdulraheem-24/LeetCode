class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numsSet = set(nums)
        longest = 0
        for num in numsSet:
            if num-1 not in numsSet:
                count = 1
                n = num + 1
                while n in numsSet:
                    count += 1
                    n += 1
                longest = max(longest, count)
        return longest