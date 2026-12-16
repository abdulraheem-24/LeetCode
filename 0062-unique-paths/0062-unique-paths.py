class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}
        def paths(i, j):
            if i <= 0 and j <= 0:
                return 1
            if j < 0 or i < 0:
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            
            max_path = paths(i, j-1) + paths(i-1, j)
            memo[(i, j)] = max_path
            return max_path
        return paths(m - 1, n - 1)