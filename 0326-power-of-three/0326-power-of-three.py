class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        def power(x):
            if x < 1:
                return False
            if x == 1:
                return True
            return power(x/3)
        return power(n)
