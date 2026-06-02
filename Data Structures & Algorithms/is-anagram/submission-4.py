class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap1 = {}

        for i in s:
            if i in hashmap1:
               hashmap1[i] += 1
            else:
               hashmap1[i] = 1
        for j in t:
            if j not in hashmap1:
               return False
            else:
               hashmap1[j] = hashmap1[j] -1 
               if hashmap1[j] == 0:
                    del hashmap1[j]

        if not hashmap1:           
            return True
        else:
            return False           
                   


        