class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        row = [1]
        for i in range(rowIndex):
            row.append((row[i] * (rowIndex-i)) // (i+1))
        return row