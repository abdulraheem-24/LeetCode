class Solution:
    def areaOfMaxDiagonal(self, dimensions: List[List[int]]) -> int:
        max_diagonal = 0
        max_area = 0
        for d in range(len(dimensions)):
            diagonal = math.sqrt((dimensions[d][0]**2) + (dimensions[d][1]**2))
            area = dimensions[d][0] * dimensions[d][1]
            if max_diagonal == diagonal:
                if max_area < area:
                    max_area = area
            elif max_diagonal < diagonal:
                max_diagonal = diagonal
                max_area = area
        return max_area
        
