class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        j = i+1
        trappedwater = 0
        current_pool = 0
        while j < len(height):
            if height[i] <= height[j]:
                trappedwater += current_pool
                current_pool = 0     
                i = j
            else:
                current_pool += height[i] - height[j]
            j += 1
        
        peak = i
        i = len(height) - 1
        j = i - 1
        current_pool = 0
        while j >= peak:
            if height[i] <= height[j]:
                trappedwater += current_pool
                current_pool = 0     
                i = j
            else:
                current_pool += height[i] - height[j]
            j -= 1        
        return trappedwater     


        