class Solution:
    def reverseVowels(self, s: str) -> str:
        l = 0
        r = len(s) - 1
        v = {"a", "e", "i", "o", "u", "A", "E", "I", "O", "U"}
        sa = list(s)
        while l < r:
            if sa[l] in v and sa[r] in v:
                sa[l], sa[r] = sa[r], sa[l]
                l += 1
                r -= 1
                continue
            if sa[l] not in v:
                l += 1
            if sa[r] not in v:
                r -= 1
        return "".join(sa)
