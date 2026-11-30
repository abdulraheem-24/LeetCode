class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        n = set()
        for i in nums:
            if i in n:
                return True
            n.add(i)
        return False