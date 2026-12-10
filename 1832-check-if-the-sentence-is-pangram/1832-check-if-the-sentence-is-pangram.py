class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        alph = [0] * 26
        for i in sentence:
            alph[ord(i) - ord("a")] += 1
        
        for a in alph:
            if a == 0:
                return False
        return True