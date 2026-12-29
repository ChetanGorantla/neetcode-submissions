class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # maintain a dp arr
        # initial value is 1
        # at a specific amount, survey all possible coins
        dp = [sys.maxsize] * (amount+1)

        #dp[0] = 1
        dp[0] = 0

        for i in range(1, amount+1):
            minval = sys.maxsize
            for coin in coins:
                if i-coin >= 0:
                    #print(dp[i-coin])
                    minval = min(minval, dp[i-coin])
            #print(minval)
            dp[i] = 1 + minval
                    
        
        #print(dp)
        return -1 if dp[amount] > amount else dp[amount]