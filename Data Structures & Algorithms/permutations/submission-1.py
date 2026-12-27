class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # return all possible permutations
        # at each step, choose an index

        out = []
        def generate(taken, path):
            nonlocal out

            if len(path) == len(nums):
                out.append(list.copy(path))
                return
            

            # need to use a value that hasn't been taken yet
            for i in range(len(nums)):
                if not taken[i]:
                    taken[i] = True
                    path.append(nums[i])
                    generate(taken, path)
                    taken[i] = False
                    path.pop()
            
        generate([False]*len(nums), [])
        return out