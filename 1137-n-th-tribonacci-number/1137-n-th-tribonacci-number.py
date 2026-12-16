class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0 : return 0
        prev2 = prev3 = 0
        prev1 = 1
        for i in range(1, n):
            prev3, prev2, prev1 = (prev2, prev1, prev1 + prev2 + prev3)
        
        return prev1