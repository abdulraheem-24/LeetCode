class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        last_seen = {}
        left = 0
        for right in range(len(s)):
            if s[right] not in last_seen:
                last_seen[s[right]] = right
            else :
                left = max(left, last_seen[s[right]] + 1)
                last_seen[s[right]] = right        
            length = right - left + 1
            longest = max(longest, length)
        return longest
