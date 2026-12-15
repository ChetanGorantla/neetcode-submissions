class Solution:
    def trap(self, height: List[int]) -> int:
        # need to keep track of running minimum
        # because that defines the level that this can go to
        # build up prefix and postfix arrays?
        # at each index for prefix, determine the max left side
        # and for postfix determine the max right side
        # based on that, compute the volume that this index can store
        # instead of that, we can do it directly with a 2 ptr
        l = 0
        r = len(height)-1
        maxleft = height[l]
        maxright = height[r]
        total = 0
        while l <= r:
            
            # shift smaller
            if height[l] <= height[r]:
                # shift this
                
                
                
                # compute the occupancy of this part
                h = max(height[l], min(maxleft, maxright))
                total += h-height[l]

                l+=1
                if l < len(height):
                    maxleft = max(maxleft, height[l])
            else:
                h = max(height[r], min(maxleft, maxright))
                total += h-height[r]
                r-=1
                if r >= 0:
                    maxright = max(maxright, height[r])
            #print(l, r, total, maxleft, maxright)
        
        return total

            