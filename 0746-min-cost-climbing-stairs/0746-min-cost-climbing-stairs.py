class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        s1 = s2 = 0
        for i in range(len(cost)):
            current = cost[i] + min(s1, s2)
            s2 = s1
            s1 = current
        
        return min(s1,s2)