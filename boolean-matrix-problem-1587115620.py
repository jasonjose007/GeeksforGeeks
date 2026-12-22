# Boolean Matrix
# Platform: GFG
# Difficulty: Medium
# Topics: Arrays, Matrix

class Solution:
    def booleanMatrix(self, mat: list[list[int]]) -> None:
        if not mat or not mat[0]:
            return
        
        R = len(mat)
        C = len(mat[0])
        
        row_flag = False
        col_flag = False
        
        # Check if first row has any 1
        for j in range(C):
            if mat[0][j] == 1:
                row_flag = True
                break
                
        # Check if first column has any 1
        for i in range(R):
            if mat[i][0] == 1:
                col_flag = True
                break
                
        # Use first row and column as markers
        for i in range(1, R):
            for j in range(1, C):
                if mat[i][j] == 1:
                    mat[i][0] = 1
                    mat[0][j] = 1
                    
        # Modify the inner matrix based on markers
        for i in range(1, R):
            for j in range(1, C):
                if mat[i][0] == 1 or mat[0][j] == 1:
                    mat[i][j] = 1
                    
        # Modify the first row if needed
        if row_flag:
            for j in range(C):
                mat[0][j] = 1
                
        # Modify the first column if needed
        if col_flag:
            for i in range(R):
                mat[i][0] = 1
