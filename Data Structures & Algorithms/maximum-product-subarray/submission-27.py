class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # constantly maintain minproduct and maxproduct
        # get the product of both and num
        # minproduct is the minimum of both and num
        # maxproduct is the maximum of both and num
        # continue on for the entire array
        # this accounts for encountering negatives

        maxprod = 1
        minprod = 1
        max_prod_seen = max(nums)
        for num in nums:
            temp_max = maxprod * num
            temp_min = minprod * num
            maxprod = max(num, temp_max, temp_min)
            minprod = min(num, temp_max, temp_min)

            max_prod_seen = max(max_prod_seen, maxprod)
        
        return max_prod_seen