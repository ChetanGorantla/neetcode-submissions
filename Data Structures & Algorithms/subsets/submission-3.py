class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # at each step, we can choose to either include or exclude
        # this number from the subset
        # at the end, add the subset to the total

        out = []
        def explore(i, curr):
            nonlocal out

            if i == len(nums):
                out.append(list.copy(curr))
                return
            
            # we're not at the end of the array yet
            # need to consider this 
            explore(i+1, curr)
            curr.append(nums[i])
            explore(i+1, curr)
            curr.pop()

        explore(0, [])
        return out
