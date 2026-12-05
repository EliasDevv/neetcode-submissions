class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left_max, right_max = [0]*n,[0]*n
        currentMax = 0
        water = 0


        for i in range(n):
            currentMax = max(currentMax, height[i])
            left_max[i] = currentMax
        
        currentMax = 0

        for i in range(n-1, -1, -1):
            currentMax = max(currentMax, height[i])
            right_max[i] = currentMax
        
        for i in range(n):
            water += min(right_max[i], left_max[i])-height[i]

        return water