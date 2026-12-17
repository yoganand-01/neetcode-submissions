from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        i =0 
        j = len(s1) -1
        while j < len(s2):
            substring = s2[i:j+1]
            #print(substring)
            if Counter(substring) == Counter(s1):
                return True
            j += 1
            i += 1
        return False        
        