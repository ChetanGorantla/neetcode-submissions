class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # binary search over the rows and then the columns
        # we need to round down

        l = 0
        r = len(matrix)-1
        col = 0
        while l <= r:
            m = (l+r+1)//2
            if matrix[m][0] < target:
                col = m
                l = m+1
                
            elif matrix[m][0] > target:
                r = m-1
            else:
                return True
        
        # row is l
        l2 = 0
        r2 = len(matrix[col])-1
        print(col)
        while l2 <= r2:
            m = (l2+r2+1)//2
            if matrix[col][m] < target:
                l2 = m+1
            elif matrix[col][m] > target:
                r2 = m-1
            else:
                return True
        
        return False
