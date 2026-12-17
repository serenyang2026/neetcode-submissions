class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        row = set()
        col = set()

        m = len(matrix)
        n = len(matrix[0])

        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    row.add(i)
                    col.add(j)
        
        for x in row:
            for j in range(n):
                matrix[x][j] = 0
        
        for y in col:
            for i in range(m):
                matrix[i][y] = 0

        

        
        