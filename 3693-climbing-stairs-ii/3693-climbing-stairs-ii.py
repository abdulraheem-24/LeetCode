class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        memo = {}
        def min_cost(i):
            if i <= 0:
                return 0
            if i in memo:
                return memo[i]

            minimum = costs[i-1] + min(
                min_cost(i-1) + 1,
                min_cost(i-2) + 4,
                min_cost(i-3) + 9,
            )
            memo[i] = minimum
            return minimum
        return min_cost(n)