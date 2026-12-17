from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        String1 = Counter(s1)
        i =0 
        j = len(s1) -1
        substring = Counter(s2[i:j+1])
        while j < len(s2):
            if i != 0:
                substring[s2[i-1]] -= 1
                substring[s2[j]] += 1

            if substring == String1:
                return True 
            j += 1
            i += 1
            
        return False        
        