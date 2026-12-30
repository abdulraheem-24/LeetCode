class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        spiral = []
        top = left = 0
        right = len(matrix[0])-1
        bottom = len(matrix)-1
        while top <= bottom and left <= right:
            for r in range(left, right+1):
                spiral.append(matrix[top][r])
            top += 1

            for b in range(top, bottom+1):
                spiral.append(matrix[b][right])
            right -= 1

            if top <= bottom:
                for l in range(right, left-1, -1):
                    spiral.append(matrix[bottom][l])
                bottom -= 1

            if left <= right:
                for u in range(bottom, top-1, -1):
                    spiral.append(matrix[u][left])
                left += 1
        
        return spiral