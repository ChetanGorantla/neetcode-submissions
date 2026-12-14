class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # without using division operator we need to maintain
        # a prefix and postfix array

        forwards = [1] + nums
        backwards = nums + [1]

        for i in range(1, len(nums)+1):
            forwards[i] *= forwards[i-1]
        
        for i in range(len(nums)-2, -1, -1):
            backwards[i] *= backwards[i+1]
        
        out = []
        for i in range(len(nums)):
            out.append(forwards[i] * backwards[i+1])

        return out