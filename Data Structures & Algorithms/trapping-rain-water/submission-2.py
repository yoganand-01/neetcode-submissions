class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        j = i+1
        trappedwater = 0
        while i < len(height) -1 and j < len(height):
            if height[i] <= height[j]:
                if j -i > 1:
                    waterlevel = min(height[i], height[j])
                    for k in range(i+1, j, 1):
                        trappedwater = trappedwater + (waterlevel - height[k])      
                i = j
                j += 1
            elif height[i] > height[j]:
                j += 1
        
        peak = i
        i = len(height) - 1
        j = i - 1
        while i > peak and j >= peak:
            if height[i] < height[j]:
                if i - j > 1:
                    waterlevel = min(height[i], height[j])
                    for k in range(j + 1, i):
                        trappedwater += waterlevel - height[k]
                i = j
                j -= 1
            else:
                j -= 1        
        return trappedwater     

