class Solution:
    def trap(self, height: List[int]) -> int:
        lmax = 0

        suffix = [0] * len(height)
        rmax = 0
        for i in range(len(height)-2,-1,-1):
            rmax = max(height[i+1], rmax)
            suffix[i] = rmax
        
        water = 0
        for i in range(1,len(height)):
            lmax = max(height[i-1], lmax)
            water += max(min(lmax, suffix[i]) - height[i], 0)
        return water





