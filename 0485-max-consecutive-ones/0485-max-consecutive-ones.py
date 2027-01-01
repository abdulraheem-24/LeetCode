class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        consecutive = 0
        count = 0
        for num in nums:
            if num == 1:
                count +=1 
            else:
                count = 0
            consecutive = max(consecutive, count)
        return consecutive
            