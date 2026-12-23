class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        return len(candyType) // 2 if len(set(candyType)) > (len(candyType) / 2) else len(set(candyType))