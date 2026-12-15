class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        memo = {}
        def min_cost(n):
            if n <= 1:
                return 0
            if n in memo:
                return memo[n]
            
            minimum = min(min_cost(n-1) + cost[n-1], min_cost(n-2) + cost[n-2])
            memo[n] = minimum
            return minimum
        return min_cost(len(cost))
            
            