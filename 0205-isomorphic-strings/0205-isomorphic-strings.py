class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        w = {}
        d = {}
        for i in range(len(s)):
            if s[i] not in w: 
                w[s[i]] = t[i]
            else:
                if w[s[i]] != t[i]:
                    return False
            
            if t[i] not in d: 
                d[t[i]] = s[i]
            else:
                if d[t[i]] != s[i]:
                    return False

        return True