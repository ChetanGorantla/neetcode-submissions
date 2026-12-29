class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # once you reach the end of the array, if the current val
        # equals target, then return 1
        # keep a memoized tracker
        # at each index, choose whether to subtract or add this value
        # we need to store the index and current value

        memo = {}
        def dp(i, curr):
            if (i, curr) in memo:
                return memo[(i, curr)]
                
            if i == len(nums):
                return curr == target
            
            
            
            # we are not at the end of the array yet
            # we need to make a decision here
            # sum up the total possibilities if we add this value
            # and if we subtract this value
            total = dp(i+1, curr-nums[i]) + dp(i+1, curr+nums[i])
            memo[(i, curr)] = total
            return total
        
        return dp(0, 0)