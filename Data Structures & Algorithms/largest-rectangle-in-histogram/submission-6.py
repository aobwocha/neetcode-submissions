class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        for i in range(len(heights)):
            start = i
            while stack and stack[-1][1] > heights[i]:
                j, h = stack.pop()
                max_area = max(max_area, (i - j) * h)
                start = j
            
            stack.append((start, heights[i]))
        
        while stack:
            j, h = stack.pop()
            max_area = max(max_area, (len(heights) - j) * h)
            start = j


        return max_area