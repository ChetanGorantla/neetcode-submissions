class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # 1 2 2 2 3
        # target = 4
        
        # if we choose to not include this element, then we need to skip all of the duplicates of this element
        # but if we choose to include it we can still use duplicates
        candidates.sort()

        # at each step, check to see if our target == 0, target < 0,
        # i == len
        # make the decision to either include or exclude this element
        out = []
        def explore(i, tgt, path):
            nonlocal out

            if tgt == 0:
                out.append(list.copy(path))
                return
            
            if tgt < 0:
                return
            
            if i == len(candidates):
                return
            

            # we are not at the end of the array and we need to fill in slack
            # include
            explore(i+1, tgt-candidates[i], path + [candidates[i]])
            # exclude
            j = i
            while j < len(candidates) and candidates[j] == candidates[i]:
                j+=1
            explore(j, tgt, path)
        
        explore(0, target, [])
        return out