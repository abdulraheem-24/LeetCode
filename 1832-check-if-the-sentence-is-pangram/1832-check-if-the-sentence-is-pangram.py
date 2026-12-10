class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        mask = 0
        for s in sentence:
            p = ord(s) - ord("a")
            bit = 1 << p
            mask = bit | mask
        return mask == (1 << 26) - 1