class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap1 = {}
        hashmap2 = {}
        for i in s:
            if i in hashmap1:
               hashmap1[i] += 1
            else:
               hashmap1[i] = 1
        for j in t:
            if j in hashmap2:
               hashmap2[j] += 1
            else:
               hashmap2[j] = 1
        for key in hashmap1 | hashmap2:
            if key not in hashmap1 or key not in hashmap2 or hashmap1[key] != hashmap2[key]:
                return False

        return True           
                   


        