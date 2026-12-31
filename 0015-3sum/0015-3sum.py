class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        sn = sorted(nums)
        triplets = []
        prv = None
        for i in range(len(sn)-2):
            if sn[i] > 0:
                break
            if sn[i] == prv:
                continue
            left = i + 1
            right = len(sn)-1
            while left < right:
                s = sn[i] + sn[left] + sn[right]
                if s == 0:
                    triplets.append([sn[i], sn[left], sn[right]])
                    left += 1
                    right -= 1
                    while left < right and sn[left] == sn[left-1]:
                        left += 1
                    while right > left and sn[right] == sn[right+1]:
                        right -= 1
                elif s < 0:
                    left += 1
                elif s > 0:
                    right -= 1
            prv = sn[i]
        return triplets
