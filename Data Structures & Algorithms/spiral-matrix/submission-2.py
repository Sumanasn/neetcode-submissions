class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        spiral=[]
        start_r=0
        end_r=len(matrix)
        start_c=0
        end_c=len(matrix[0])

        while start_r < end_r and start_c < end_c:
            for row in range(start_c,end_c):
                spiral.append(matrix[start_r][row])
            start_r+=1
            
            for col in range(start_r,end_r):
                spiral.append(matrix[col][end_c-1])    
            end_c-=1

            if start_r<end_r:

                for row in range(end_c-1,start_c-1,-1):
                    spiral.append(matrix[end_r-1][row])
                end_r-=1

            if start_c<end_c:
                for col in range(end_r-1,start_r-1,-1):
                    spiral.append(matrix[col][start_c])
                start_c+=1
            
        return spiral
        


        