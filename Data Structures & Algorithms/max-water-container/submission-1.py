class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left = 0
        right = n - 1

        max_area =  0
        
        while left < right:
            length = right - left
            width = min(heights[left], heights[right])

            area = length * width

            max_area = max(max_area, area) 

             # Move the pointer pointing to the shorter line
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return max_area    
        