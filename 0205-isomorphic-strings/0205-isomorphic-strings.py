class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        w = {}
        d = {}
        for i in range(len(s)):
            if s[i] in w and w[s[i]] != t[i]: 
                return False
            
            if t[i] in d and d[t[i]] != s[i]:
                return False

            w[s[i]] = t[i]
            d[t[i]] = s[i]
            
        return True