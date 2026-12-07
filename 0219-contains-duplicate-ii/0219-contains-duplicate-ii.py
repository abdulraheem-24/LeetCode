class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        slide = set()
        j = 0
        for i in range(len(nums)):
            if nums[i] in slide:
                return True 
            else :
                slide.add(nums[i])
            if i - j == k :
                slide.remove(nums[j])
                j += 1
        return False