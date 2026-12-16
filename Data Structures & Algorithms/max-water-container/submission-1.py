class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # start from left and rightmost 
        # work our way in, whicher pointer has the less height you move in 

        l = 0
        r = len(heights) - 1
        max_area = 0 

        while l < r: 
            current_left_height = heights[l]
            current_right_height = heights[r]

            area = (r - l) * min(current_left_height, current_right_height)
            max_area = max(max_area, area) 

            if current_left_height < current_right_height: 
                l += 1 
                while(l < r and current_left_height >= heights[l]): 
                    l += 1
            else: 
                r -= 1
                while(l < r and current_right_height >= heights[r]): 
                    r -= 1

        return max_area 