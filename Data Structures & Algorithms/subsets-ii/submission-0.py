class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # return all possible subsets of integers, without duplicates
        # sort
        # at each step, decide whether or not we want to include this in the subset
        # if we choose to exclude this from the subset, then skip all duplicates
        
        nums.sort()
        out = []
        def search(i, path):
            nonlocal out

            if i == len(nums):
                out.append(list.copy(path))
                return

            # we are not at the end of nums yet

            # make a decision
            # include
            search(i+1, path + [nums[i]])

            # exclude
            # skip all duplicates
            j = i
            while j < len(nums) and nums[j] == nums[i]:
                j+=1
            
            search(j, path)
        search(0, [])
        return out