class MedianFinder:
    # we need to maintain a lower maxheap and upper minheap
    # we also need to maintain a size
    # we need to always keep one side with len >= the other side
    # let's keep the upper minheap >= maxheap len
    # whenever we want to add a number, check to see which heap it belongs
    # based on the heads
    # if it belongs in the upper but len(upper) > len(lower),
    # pop upper, add to lower, and add new to upper
    # if equivalent length, just add to upper

    # if it belongs in lower, check to see if len(lower) == len(upper)
    # if so, pop from lower, push that to upper, and append to lower
    # otherwise, just append to lower

    # edge case is when there is only one number
    # we must set both values to that number
    # and when we add in the next element, delete the entry for wherever 
    # we're adding to

    # that means self.size == 1 needs to be our first outer condition

    # when finding a median, we need to see what the size is
    def __init__(self):
        self.lower = [] # maxheap
        self.upper = [] # minheap
        self.size = 0

    def addNum(self, num: int) -> None:
        if self.size == 0:
            heapq.heappush(self.lower, -num)
            heapq.heappush(self.upper, num)
        elif self.size == 1:
            # the value is the same
            # check to see which one it belongs in
            if num < self.upper[0]:
                # this new number belongs in lower
                self.lower = [-num]
            else:
                # this new number belongs in upper
                self.upper = [num]
        else:
            if len(self.lower) == len(self.upper):
                # check to see which one it belongs in
                if num < -self.lower[0]:
                    # it truly belongs in lower
                    # pop from lower, add lower to higher, and add true to lower
                    popped = heapq.heappop(self.lower)
                    heapq.heappush(self.upper, -popped)
                    heapq.heappush(self.lower, -num)
                else:
                    # it belongs in upper
                    heapq.heappush(self.upper, num)
            else:
                # upper is larger than lower
                # check where it truly fits
                # see if it's less than self.upper[0]
                if num < self.upper[0]:
                    # append to lower
                    heapq.heappush(self.lower, -num)
                else:
                    # pop from upper, push that to lower, push new to upper
                    popped = heapq.heappop(self.upper)
                    heapq.heappush(self.lower, -popped)
                    heapq.heappush(self.upper, num)

        self.size+=1

    def findMedian(self) -> float:
        #print(self.lower, self.upper)
        # if the length is odd, it's always upper's head
        #if the length is even, it's the mean
        if self.size % 2 == 0:
            return float(-self.lower[0] + self.upper[0]) / 2
        else:
            return self.upper[0]
        
        