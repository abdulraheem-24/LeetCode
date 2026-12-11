class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        i = j = k = s = 0
        while i < len(word1) and j < len(word2):
            
            if word1[i][k] != word2[j][s]:
                return False

            k += 1
            s += 1

            if k == len(word1[i]):
                i += 1
                k = 0
            
            if s == len(word2[j]):
                j += 1
                s = 0
        

        return i == len(word1) and j == len(word2)
            
                

            