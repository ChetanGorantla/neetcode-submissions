class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # use two pointers, move outwards to in
        # how do we decide if we should move left or right ptr?
        # if the current sum is greater than target
        # we need to decrease the sum so shift r-1
        # if we need to increase the sum shift l+1
        l = 0
        r = len(numbers)-1
        while l < r:
            if numbers[l] + numbers[r] == target:
                return [l+1, r+1]
            
            if numbers[l] + numbers[r] > target:
                r-=1
            elif numbers[l] + numbers[r] < target:
                l+=1
        
        return None