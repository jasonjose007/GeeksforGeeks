# Rotate by 90 degree
# Platform: GFG
# Difficulty: Medium
# Topics: Matrix

class Solution:
    def rotateMatrix(self, mat: list[list[int]]) -> None:
        n = len(mat)
        
        # Step 1: Transpose the matrix
        for i in range(n):
            for j in range(i + 1, n):
                mat[i][j], mat[j][i] = mat[j][i], mat[i][j]
                
        # Step 2: Reverse each column to get anti-clockwise 90-degree rotation
        for j in range(n):
            start = 0
            end = n - 1
            while start < end:
                mat[start][j], mat[end][j] = mat[end][j], mat[start][j]
                start += 1
                end -= 1