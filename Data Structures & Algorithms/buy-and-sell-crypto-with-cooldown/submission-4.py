class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # need to track the index and whether you are buying or selling
        # if you're buying, choose whether to skip or buy this
        # if you're selling, choose whether to skip or sell this
        # memoize based on (index, buy/sell)
        
        # decision == 0 : buy
        # decision == 1: sell

        # i think instead of decision we track the last buy
        # if its negative that means we bought
        # if its positive that means we sold

        # no but if we do that we can't differentiate zeros
        # this cannot be how it's done
        # store whether or not we're holding
        memo = {}
        def count(i, holding):
            if i >= len(prices):
                return 0
            
            if (i, holding) in memo:
                return memo[(i, holding)]
            
            # we have not explored this and we are not at the end
            # make a decision 
            profit = 0
            if holding:
                # we need to decide whether or not to sell
                profit = max(prices[i] + count(i+2, False), count(i+1, True))
            else:
                profit = max(-prices[i] + count(i+1, True), count(i+1, False))
            
            memo[(i, holding)] = profit
            return profit
        
        return count(0, False)

            
