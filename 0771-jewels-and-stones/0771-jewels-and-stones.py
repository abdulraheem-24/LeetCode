class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        alph = [False] * 52
        for j in jewels:
            if ord(j) >= ord("a"):
                alph[ord(j) - ord("a")] = True
            else :
                alph[ord(j) - ord("A") + 26] = True
        count = 0
        for s in stones:
            if ord(s) >= ord("a"):
                if alph[ord(s) - ord("a")] == True:
                    count += 1  
            else :
                if alph[ord(s) - ord("A") + 26] == True:
                    count += 1  
        return count