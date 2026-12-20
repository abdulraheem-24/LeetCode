class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        memo = {}
        def falling_sum(i, j):
            if i < 0 or j < 0 or j >= len(matrix[0]):
                return float("inf")
            if i == 0:
                return matrix[i][j]
            if (i, j) in memo:
                return memo[(i, j)]
            
            min_sum = matrix[i][j] + min(falling_sum(i-1, j), falling_sum(i-1, j - 1), falling_sum(i-1, j + 1))
            memo[(i, j)] = min_sum
            return min_sum
        return min(falling_sum(len(matrix)-1, j) for j in range(len(matrix[-1])))
            