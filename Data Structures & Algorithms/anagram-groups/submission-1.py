from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams= {}
        count = 26 *[0]
        for str in strs:
            key = tuple(sorted(Counter(str).items()))
            if key in anagrams:
                anagrams[key].append(str)
            else:
                anagrams[key] = [str]       
        return list(anagrams.values())        
