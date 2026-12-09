class Solution:
    def trap(self, height: List[int]) -> int:
        #pour un indice i, water[i] = min(max_left, max_right) - height[i]
        # avec max_left = max(height[:i-1]) et max_right = max(height[i+1:])
        suffix = [0]*(len(height))
        max_r = 0
        for i in range(len(height)-1, 0, -1):
            max_r = max(max_r, height[i])
            suffix[i-1] = max_r
        
        max_l = 0
        water = 0
        for i in range(len(height)):
            water += max((min(max_l, suffix[i]) - height[i]),0)
            max_l = max(max_l, height[i])
        return water
