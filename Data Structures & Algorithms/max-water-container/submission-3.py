class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = 0
        R = len(heights) - 1
        max_area = (R-L)*min(heights[R],heights[L])
        while L < R :
            if heights[L] > heights[R]:
                R-=1
            else:
                L+=1
            area = (R-L)*min(heights[R],heights[L])
            max_area = max(max_area, area)
        return max_area

