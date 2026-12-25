class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # we have to use a maxheap where priority is # of tasks left
        # of this type
        # we also need a cooldown section
        
        # at each step, 
        # pull from the waiting area based on current cycle vs
        # when their cycle cooldown expires
        # right now, all items in the queue are valid to run this cycle
        # poll a candidate from the front of the maxheap
        # run it, decrement its priority, and place into cooldown 
        # if maxheap is empty, cycle pad to the next available cooldown
        
        # we don't actually need to store the tasks themselves
        
        curr = 0
        maxheap = [] # stores -count
        cooldown = [] # stores (cooldown expiration, -count)

        # initialize our maxheap
        freq = defaultdict(int)
        for task in tasks:
            freq[task]+=1

        for task in freq:
            heapq.heappush(maxheap, -freq[task])

        while maxheap or cooldown:
            #print(maxheap, cooldown)
            while cooldown and cooldown[0][0] <= curr:
                entrance = heapq.heappop(cooldown)
                heapq.heappush(maxheap, entrance[1])
            
            # if there is nothing ready, jump
            if len(maxheap) == 0:
                jump = heapq.heappop(cooldown)
                curr = jump[0]
                heapq.heappush(maxheap, jump[1])
            
            # pop our candidate from the front of the heap
            candidate = heapq.heappop(maxheap)
            #print(curr)
            
            # put into cooldown if there's still more left
            if candidate+1 < 0:
                heapq.heappush(cooldown, (curr+n+1, candidate+1))

            # shift cycle count forwards
            curr+=1
            
        return curr
            


