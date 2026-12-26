class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        if rowIndex <= 0:
            return [1]

        tri = [1,1]
        for i in range(2, rowIndex + 1):
            r = [1] * (i + 1)
            for j in range(1, i):
                r[j] = tri[j] + tri[j-1]
            tri = r

        return tri