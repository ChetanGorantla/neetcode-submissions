class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # start bfs from every rotten fruit
        # keep a total of the fresh fruit
        # every time we encounter a fresh fruit in bfs, add that to
        # the bfs queue and decrement the counter
        # when we have no more items left in the queue, if
        # the counter equals 0, return time, else return -1 because
        # there was an isolated fruit

        queue = deque()
        fresh = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    fresh+=1
                if grid[i][j] == 2:
                    queue.append((i,j))
                    
        if fresh == 0:
            return 0

        time = -1
        dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        while queue:
            time+=1
            qlen = len(queue)
            for i in range(qlen):
                curr = queue.popleft()
                

                for xdir, ydir in dirs:
                    newx = curr[0] + xdir
                    newy = curr[1] + ydir
                    if not (newx >= 0 and newy >= 0 and newx < len(grid) and newy < len(grid[newx]) and grid[newx][newy] == 1):
                        continue
                    
                    # valid and fresh cell
                    queue.append((newx, newy))
                    # mark this as rotten so that we don't double count
                    grid[newx][newy] = 2
                    fresh-=1
        
        return time if fresh == 0 else -1
