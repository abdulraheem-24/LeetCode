class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        pos = {}
        for i in range(len(nums)):
            if nums[i] in pos:
                if abs(pos[nums[i]] - i) <= k:
                    return True
                pos[nums[i]] = i
            else :
                pos[nums[i]] = i
        return False