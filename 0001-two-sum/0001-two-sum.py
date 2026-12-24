class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        last = {}
        for i in range(len(nums)):
            if target - nums[i] in last:
                return [i, last[target-nums[i]]]
            last[nums[i]] = i

            