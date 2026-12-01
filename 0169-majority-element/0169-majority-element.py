class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = {}
        for i in nums:
            if i in freq:
                freq[i] += 1
            else :
                freq[i] = 1
        mej = 0
        count = 0
        for j in freq:
            if freq[j] > count:
                mej = j
                count = freq[j]
        return mej