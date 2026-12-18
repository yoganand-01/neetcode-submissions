from collections import Counter 
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return  ""
        target = Counter(t)
        need = len(target)
        have = 0
        minLength = float("inf")
        window = {}
        result = [-1, -1]

        left = 0
        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(s[right], 0) + 1

            if char in target and window[char] == target[char]:
                have += 1

            while have == need: 
                if right -left +1 < minLength:
                    result = [left, right]
                    minLength = right - left + 1

                leftChar = s[left]
                window[leftChar] -= 1
                if leftChar in target and window[leftChar] < target[leftChar]:
                    have -= 1
                left += 1
        l, r = result
        return s[l:r+1] if minLength != float("inf") else ""     




            








