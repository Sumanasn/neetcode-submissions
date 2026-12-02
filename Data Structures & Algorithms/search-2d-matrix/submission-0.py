class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        

        while not matrix or not matrix[0]:
            return False
        m,n=len(matrix),len(matrix[0])
        l=0
        r=m*n-1

        while l<=r:
            mid=(l+r)//2
            mid_val=matrix[mid//n][mid%n]
            if target==mid_val:
                return True
            elif target<mid_val:
                r=mid-1
            else:
                l=mid+1
        return False
        