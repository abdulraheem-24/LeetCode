class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        f = {}
        for s in arr:
            if s in f:
                f[s] += 1
            else :
                f[s] = 1
        di = []
        for key, value in f.items():
            if value == 1:
                di.append(key)
        return di[k - 1] if k-1 < len(di) else ""