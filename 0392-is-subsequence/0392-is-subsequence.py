class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        positions = {}

        for i, char in enumerate(t):
            if char not in positions:
                positions[char] = []

            positions[char].append(i)

        prev = -1
        for c in s:
            if c not in positions:
                return False
            
            indices = positions[c]
            idx = bisect_right(indices, prev)

            if idx == len(indices):
                return False

            prev = indices[idx]
        
        return True