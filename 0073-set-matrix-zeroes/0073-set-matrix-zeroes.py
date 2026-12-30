class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        first_row_zero = 0 in matrix[0]
        first_column_zero = False
        for row in matrix:
            if row[0] == 0:
                first_column_zero = True
                break
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[i])):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
        
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[i])):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0
        
        if first_row_zero:
            for h in range(len(matrix[0])):
                matrix[0][h] = 0
        
        if first_column_zero:
            for rows in matrix:
                rows[0] = 0


