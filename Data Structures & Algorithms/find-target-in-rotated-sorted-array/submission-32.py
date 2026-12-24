class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # find the item in the rotated sorted array
        l = 0
        r = len(nums)-1
        # we need to end up with l as the index
        # if nums[l] != target return -1


        
        while l <= r:
            
            m = (l+r)//2
            print(l, m, r)
            # check middle and left and right
            # if nums[m] < target
            #   if nums[m] > nums[r]
            # then it hapens on the left
            #   if nums[m] < nums[r]
            # then it happens on the right

            # if nums[m] > target
            #   if nums[l] < target, it happens on the left
            #   if nums[l] > target, it happens on the right

            if nums[m] == target:
                return m
            
            if nums[m] < nums[r]:
                if target > nums[m] and target <= nums[r]:
                    l = m+1
                else:
                    r = m-1
            else:
                if nums[l] <= target and target < nums[m]:
                    r = m-1
                else:
                    l = m+1
            
        
        return -1