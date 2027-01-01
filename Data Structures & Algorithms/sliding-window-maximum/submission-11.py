class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # use l as our for loop variable
        # and use r as our while loop variable
        # so that we can get the first case
        # how can we evaluate what is the max at this range?
        # when we compress, we need to decrement the count
        # when we expand, we need to increment the count
        # continually compare the maximum 
        # what do we do when we compress and lose the maximum (count == 0)
        # we need to find the next best candidate
        # this may incur an O(N) scan worst case
        # which is suboptimal
        # how can we improve that speedup? by maintaining a maxheap?
        # we can do this O(logn) 
        # and whenever we need to locate a max value
        # we need to pop from the head while the head is out of range
        # so the maxheap needs to store (-num, index)
        # so we don't actually need to have a hashmap of frequencies
        # because when we encounter a value, we can just add its tuple
        # and no action is needed when we compress
        # we can just filter through candidates as needed when identifying
        q = deque()
        r = 0
        l = 0
        out = []
        while r < len(nums):
            # pop all values in the queue that are less than nums[r]
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            # pop left any value that is out of our window
            # we only need to pop one value because we do the
            # check every iteration so old values are immediately
            # pushed out
            if q[0] < l:
                q.popleft()
            
            if r >= k-1:
                out.append(nums[q[0]])
                l+=1
            
            r+=1
        
        return out

