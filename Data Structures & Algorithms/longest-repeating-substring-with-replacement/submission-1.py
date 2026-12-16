class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        left = 0
        subStringLength = 0
        for right, ch in enumerate(s):
            counts[ch] = counts.get(ch, 0) + 1

            while ((right - left + 1) - max(counts.values())) > k:
                counts[s[left]] -= 1
                left += 1
            subStringLength = max(subStringLength, right -left +1)
        return subStringLength       

