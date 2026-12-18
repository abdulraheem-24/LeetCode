class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        memo = {}
        def path_sum(i, j):
            if i == 0 and j == 0:
                return grid[i][j]
            if i < 0 or j < 0:
                return float("inf")
            if (i, j) in memo:
                return memo[(i, j)]
            min_sum = grid[i][j] + min(path_sum(i-1, j), path_sum(i, j-1))
            memo[(i, j)] = min_sum
            return min_sum
        return path_sum(len(grid)-1, len(grid[0])-1)
