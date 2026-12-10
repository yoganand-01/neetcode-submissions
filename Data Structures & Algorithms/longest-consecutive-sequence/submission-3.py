class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        numbers = (sorted(set(nums)))
        maxlength = 1
        startpoint = 0
        j = 1
        while j < len(numbers):
            if numbers[j-1]+1 == numbers[j]:
                maxlength = max(maxlength, j - startpoint+1)
            else: 
                startpoint = j
            j += 1    
        return maxlength           

