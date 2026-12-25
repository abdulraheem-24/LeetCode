class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        f = {}
        for s in strs:
            sd = tuple(sorted(s))
            if sd in f:
                f[sd].append(s)
            else:
                f[sd] = [s]
        return list(f.values())