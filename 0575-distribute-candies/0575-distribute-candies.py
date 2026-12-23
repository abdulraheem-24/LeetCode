class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        d = {}
        for c in candyType:
            if c not in d: 
                d[c] = 1
        return min(len(d), len(candyType) // 2)