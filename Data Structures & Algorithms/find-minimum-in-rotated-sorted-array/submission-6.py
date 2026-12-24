class Solution:
    def findMin(self, nums: List[int]) -> int:
        # need to find the pivot point
        # compare middle value with left and right
        # if middle > left but middle < right, then the pivot happens
        # on the right so shift right
        # if middle is < left but middle 

        # if middle < left, the pivot HAS to happen on the left
        # if middle > left, compare against right
        # if left < right, it happens on the left
        # if left > right, it happens on the right

        l = 0
        r = len(nums)-1

        while l < r:
            m = (l+r)//2
            if nums[m] > nums[r]:
                l = m+1
            else:
                r = m
        
        return nums[l]