class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        left = 0
        right = 0
        freq = {}
        max_length = 0
        for right in range(len(s)):
            if s[right] in freq :
                freq[s[right]] += 1
            else : 
                freq[s[right]] = 1
            while freq[s[right]] > 2:
                freq[s[left]] -= 1
                left += 1
            max_length = max(max_length, right - left + 1)
        return max_length