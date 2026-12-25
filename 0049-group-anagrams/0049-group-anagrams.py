class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = {}
        for word in strs:
            freq = [0] * 26
            for l in word:
                freq[ord(l) - ord("a")] += 1
            f = tuple(freq)
            if f in group:
                group[f].append(word)
            else:
                group[f] = [word]
        return list(group.values())