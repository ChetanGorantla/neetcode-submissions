class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # find minimum rate at which we can eat all bananas within
        # h hours
        # we need to binary search over the range of [minrate, maxrate]
        # and at a certain middle rate, we need to see
        # how many hours it takes us to consume all piles
        # if hours <= h, we have some slack to work with, so up the range
        # l = minrate+1 and store found as minrate
        # if hours > h, we have expended too much, so down the range
        # r = minrate-1

        # max rate is the max value of the piles
        minrate = 1
        maxrate = max(piles)
        rate = 1
        # we're looking for the MINIMUM rate
        while minrate <= maxrate:
            m = (minrate+maxrate)//2

            hours = 0
            for num in piles:
                hours += math.ceil(num/m)
            if hours <= h:
                rate = m
                maxrate = m-1
            else:
                minrate = m+1
        
        return rate
            


