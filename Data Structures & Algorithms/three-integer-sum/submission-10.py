class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # fix a number and then do two pointer with the rest
        # but first we need to sort
        # how can we avoid having duplicate triples?
        # i want to force some property
        # but i don't think i can so i might just have to use a set


        nums.sort()
        out = []
        for i in range(len(nums)):
            if nums[i] > 0:
                break
            
            # skip i values that are already chosen
            # skip duplicate i values
            if i > 0 and nums[i] == nums[i-1]:
                continue
                
            target = 0-nums[i]
            l = i+1
            r = len(nums)-1
            # switch l to be the most possible
            
            while l < r:
                currsum = nums[l] + nums[r]
                if currsum == target:
                    # try to keep shifting both l and r
                    # together?
                    
                    out.append([nums[i], nums[l], nums[r]])
                    l+=1
                    r-=1
                    # skip all duplicates
                    while l < r and nums[l] == nums[l-1]:
                        l+=1

                elif currsum > target:
                    r-=1
                else:
                    l+=1
        
        return out