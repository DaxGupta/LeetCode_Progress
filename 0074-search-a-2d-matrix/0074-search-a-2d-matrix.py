class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m,n=len(matrix),len(matrix[0])
        left=0
        right=(m*n)-1

        while right>=left:
            mid=(left+right)//2
            mid_row,mid_col=divmod(mid,n)

            if matrix[mid_row][mid_col]==target:
                return True
            elif matrix[mid_row][mid_col]>target:
                right=mid-1
            elif matrix[mid_row][mid_col]<target:
                left=mid+1
            
        return False