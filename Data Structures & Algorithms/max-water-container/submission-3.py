class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # shift the smaller bar each time
        l = 0
        r = len(heights)-1
        # area computed by r-l x min(h[r], h[l])
        maxarea = 0
        while l < r:
            maxarea = max(maxarea, (r-l) * min(heights[r], heights[l]))
            if heights[l] <= heights[r]:
                l+=1
            else:
                r-=1
        
        return maxarea