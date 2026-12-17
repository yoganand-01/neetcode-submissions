from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): 
            return False
            
        String1 = [0] * 26
        window_count = [0] * 26

        for k in range(len(s1)):
            String1[ord(s1[k]) - ord('a')] += 1
            window_count[ord(s2[k]) - ord('a')] += 1

        if String1 == window_count:
            return True

        i =1
        j = len(s1) -1
        while j+1 < len(s2):
            window_count[ord(s2[i-1]) - ord('a')] -= 1
            window_count[ord(s2[j+1]) - ord('a')] += 1

            if window_count == String1:
                return True 
            j += 1
            i += 1
            
        return False        
        