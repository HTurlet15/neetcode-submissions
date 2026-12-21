class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        rect = [] #start_index, height
        max_area = 0

        for i , h in enumerate(heights):
            start = i
            while rect and h < rect[-1][1]:
                pop_id, pop_h = rect.pop()
                area = (i - pop_id) * pop_h
                max_area = max(max_area, area)
                start = pop_id
            rect.append((start, h))
            
        while rect :
                pop_id, pop_h = rect.pop()
                area = (len(heights) - pop_id) * pop_h
                max_area = max(max_area, area)
            
        return max_area
