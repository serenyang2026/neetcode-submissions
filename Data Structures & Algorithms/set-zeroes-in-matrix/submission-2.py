class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m = len(matrix)
        n = len(matrix[0])
        rowZero = False
        # find all zeros and mark the row and col
        for r in range(m):
            for c in range(n):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0
                    if r > 0:
                        matrix[r][0] = 0
                    else:
                        rowZero = True
        # change all rows & cols to zero
        for r in range(1, m):
            for c in range(1, n):
                if matrix[0][c]== 0 or matrix[r][0]== 0:
                    matrix[r][c] = 0
        
        if matrix[0][0] == 0:
            for r in range(m):
                matrix[r][0] = 0
        
        if rowZero:
            for c in range(n):
                matrix[0][c] = 0
        

        

        
        