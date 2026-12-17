class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        memo = {}
        def uniquePaths(m, n):
            if m < 0 or n < 0:
                return 0
            if obstacleGrid[m][n] == 1:
                return 0
            if m == 0 and n == 0:
                return 1
            if (m, n) in memo:
                return memo[(m, n)]
            paths = uniquePaths(m, n - 1) + uniquePaths(m - 1, n)
            memo[(m, n)] = paths
            return paths
        return uniquePaths(len(obstacleGrid) - 1,len(obstacleGrid[0]) - 1)