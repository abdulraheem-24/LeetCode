class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        f = s = t = float("-inf")
        for num in nums:
            if num in {f,s,t}:
                continue
            if num > f:
                f, s, t = num, f, s
            elif num > s:
                s, t = num, s
            elif num > t:
                t = num
        
        return t if t != float("-inf") else f