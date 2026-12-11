class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        st1 = ""
        st2 = ""
        for c in word1:
            st1 += c
        for c in word2:
            st2 += c
        return st1 == st2