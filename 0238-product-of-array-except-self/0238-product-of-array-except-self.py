class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        answer = []
        prefix = 1
        for i in range(len(nums)):
            answer.append(prefix)
            prefix *= nums[i]
        
        suffix = 1
        for k in range(len(nums) - 1, -1, -1):
            answer[k] *= suffix
            suffix *= nums[k]

        return answer