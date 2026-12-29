class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # call dp on each cell
        # keep track of a visited array OR just set to 0
        # when we explore an unvisited cell, return 1 + backtrack all directions

        # if we're out of bounds, return 0
        # if we're 0, return 0
        # if we're 1, this is the first time exploring this. 
        # set this cell to zero and return 1 + explore all directions
        def explore(r, c):
            if not (r >= 0 and c >= 0 and r < len(grid) and c < len(grid[r])):
                return 0
            
            if grid[r][c] == 0:
                return 0
            
            # unexplored land mass
            grid[r][c] = 0
            return 1 + explore(r+1, c) + explore(r-1, c) + explore(r, c+1) + explore(r, c-1)
        
        maxarea = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                maxarea = max(maxarea, explore(i, j))
        
        return maxarea