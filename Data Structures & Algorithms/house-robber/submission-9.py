class Solution:
    def rob(self, nums: List[int]) -> int:
        # from this house, determine the most amount of money from here
        # to the end
        # it is the max of taking current and skipping next or
        # skipping current

        # now let's do this bottom-up
        dp = [0]*(len(nums)+2)

        # at each i, set dp[i] to be max(dp[i-1], dp[i-2] + nums[i-2])
        for i in range(2, len(nums)+2):
            dp[i] = max(dp[i-1], dp[i-2]+nums[i-2])
        
        return dp[-1]
