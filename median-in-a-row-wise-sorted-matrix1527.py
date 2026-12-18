# Median in Row-Wise Sorted Matrix
# Platform: GFG
# Difficulty: Medium
# Topics: Matrix, Binary Search

import bisect

class Solution:
    def median(self, mat: list[list[int]]) -> int:
        r = len(mat)
        c = len(mat[0])
        
        low = min(mat[i][0] for i in range(r))
        high = max(mat[i][c - 1] for i in range(r))
        
        desired = (r * c) // 2
        
        while low <= high:
            mid = (low + high) // 2
            
            # Count elements <= mid in the matrix
            count = 0
            for i in range(r):
                count += bisect.bisect_right(mat[i], mid)
                
            if count <= desired:
                low = mid + 1
            else:
                high = mid - 1
                
        return low