class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        freq = {}
        left = 0
        for right in range(len(s)):
            if s[right] in freq:
                freq[s[right]] += 1
            else :
                freq[s[right]] = 1
            
            while freq[s[right]] > 1:
                freq[s[left]] -= 1
                left += 1
            length = right - left + 1
            longest = max(longest, length)
        return longest
