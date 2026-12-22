class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # each number can represent an index in the array
        # if we repeat visiting an index, we know the repeat
        # when visiting mark as 0
        # if each is unique, then starting at any index brings us to all
        # uniques
        ind = nums[0]
        while nums[ind] != 0:
            old = ind
            ind = nums[old]
            nums[old] = 0
        
        return ind
            