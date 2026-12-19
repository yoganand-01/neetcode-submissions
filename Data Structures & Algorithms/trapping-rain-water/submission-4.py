class Solution:
    def trap(self, height: list[int]) -> int:
        if not height:
            return 0
            
        n = len(height)
        left_max = [0] * n
        right_max = [0] * n
        
        # 1. Fill prefix max array
        left_max[0] = height[0]
        for i in range(1, n):
            left_max[i] = max(left_max[i - 1], height[i])
            
        # 2. Fill suffix max array
        right_max[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], height[i])
            
        # 3. Sum trapped water at each index
        trapped_water = 0
        for i in range(n):
            trapped_water += min(left_max[i], right_max[i]) - height[i]
            
        return trapped_water
