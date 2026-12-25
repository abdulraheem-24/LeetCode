class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        f = {}
        for i in range(len(strs)):
            std = "".join(sorted(strs[i]))
            if std in f:
                f[std].append(strs[i])
            else:
                f[std] = [strs[i]]
        ga = []
        for g in f.values():
            ga.append(g)
        return ga