class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        dp = [float("inf")] + matrix[-1][:] + [float("inf")]
        
        for i in range(len(matrix)-2, -1, -1):
            current = [float("inf")] * (len(matrix[i]) + 2)
            for j in range(1, len(matrix[i])+1):
                current[j] = matrix[i][j-1] + min(dp[j], dp[j-1], dp[j+1])
            dp = current
        return min(dp[1:-1])