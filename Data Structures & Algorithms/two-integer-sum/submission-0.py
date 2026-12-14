class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # maintain a hashmap of values : index
        # so that as we scan, if we've visited a complement, we can
        # return the indices
        # fully one pass soluton

        found = {}

        for i in range(len(nums)):
            complement = target-nums[i]
            if complement in found:
                return [found[complement], i]
            
            found[nums[i]] = i
        
        return None