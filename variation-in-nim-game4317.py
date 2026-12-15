# Modified Game of Nim
# Platform: GFG
# Difficulty: Medium
# Topics: Bit Magic, Game Theory

class Solution:
    def findWinner(self, arr):
        xor_sum = 0
        for x in arr:
            xor_sum ^= x
        
        if xor_sum == 0:
            return 1
        
        n = len(arr)
        if n % 2 == 1:
            return 2
        else:
            return 1
