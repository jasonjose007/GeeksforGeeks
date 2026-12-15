# Tower Of Hanoi
# Platform: GFG
# Difficulty: Medium
# Topics: Recursion

class Solution:
    def towerOfHanoi(self, n: int, fromm: int, to: int, aux: int) -> int:
        if n == 0:
            return 0
        return (1 << n) - 1