class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [[0,0]]
        max_rect = 0

        for h in heights:
            maxi = 0
            while h < stack[-1][0] :
                maxi = max(maxi, stack[-1][1])
                stack.pop()

            if stack[-1][0] != h :
                stack.append([h, maxi])

            for i in range(len(stack)):
                stack[i][1] += 1

            max_rect = max([max_rect] + [i*v for i, v in stack])
            
        return max_rect
