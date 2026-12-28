class Solution:
    def rob(self, nums: List[int]) -> int:
        # from this house, determine the most amount of money from here
        # to the end
        # it is the max of taking current and skipping next or
        # skipping current

        memo = {}
        def search(i):
            if i in memo:
                return memo[i]
            if i >= len(nums):
                return 0
            
            total = max(nums[i] + search(i+2), search(i+1))
            memo[i] = total
            return total
    
        return search(0)
