# Ways to Reach the n'th Stair
# Platform: GFG
# Difficulty: Medium
# Topics: sliding-window, Dynamic Programming, Mathematics

class Solution:
    def countWays(self, n: int) -> int:
        if n <= 1:
            return 1
        
        prev2 = 1
        prev1 = 1
        
        for _ in range(2, n + 1):
            current = prev1 + prev2
            prev2 = prev1
            prev1 = current
            
        return prev1
