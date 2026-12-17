# Raise to Power of Its Own Reverse
# Platform: GFG
# Difficulty: Medium
# Topics: Mathematics, Recursion, Divide and Conquer

class Solution:
    def reverseExponentiation(self, n):
        rev = int(str(n)[::-1])
        return n ** rev