class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        memo = {}
        def minsum(i, j):
            if i < 0 or j < 0 or j >= len(triangle[i]):
                return float("inf")
            if i == 0 and j == 0:
                return triangle[i][j]
            if (i, j) in memo:
                return memo[(i, j)]
            total = triangle[i][j] + min(minsum(i-1, j), minsum(i-1, j-1))
            memo[(i, j)] = total
            return total
        last_row = len(triangle) - 1
        return min(minsum(last_row, j) for j in range(len(triangle[-1])))