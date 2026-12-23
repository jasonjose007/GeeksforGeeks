# Duplicate Rows in Binary Matrix
# Platform: GFG
# Difficulty: Medium
# Topics: Matrix, Trie, Advanced Data Structure

class Solution:
    def repeatedRows(self, mat):
        seen = set()
        result = []
        for i, row in enumerate(mat):
            # Convert list to tuple so it can be hashed and stored in a set
            row_tuple = tuple(row)
            if row_tuple in seen:
                result.append(i)
            else:
                seen.add(row_tuple)
        return result
