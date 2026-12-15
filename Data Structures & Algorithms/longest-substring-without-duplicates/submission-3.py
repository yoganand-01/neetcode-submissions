class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        longestLength = 0
        i = 0
        for j in range(len(s)):
            if s[j] in seen and seen[s[j]] >= i:
                i = seen[s[j]] +1 
            seen[s[j]] = j
            longestLength = max(longestLength, j - i +1)
        return longestLength




        