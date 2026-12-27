class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # at each step we can make the decision to either recount this
        # or shift to the next option
        # base case is that our target == 0 (success)
        # target < 0 is failure, i == len(nums) failure

        out = []
        def search(i, tgt, path):
            nonlocal out

            if tgt == 0:
                out.append(list.copy(path))
                return
            
            if tgt < 0:
                return
            
            if i == len(nums):
                return
            
            # we have not reached the end of the array and we need to
            # consume
            
            # explore the option of reusing this
            search(i, tgt-nums[i], path + [nums[i]])
            search(i+1, tgt, path)
        search(0, target, [])
        return out