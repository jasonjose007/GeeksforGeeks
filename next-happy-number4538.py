# Next Happy Number
# Platform: GFG
# Difficulty: Medium
# Topics: Recursion

class Solution:
    def nextHappy(self, n):
        def isHappy(num):
            visited = set()
            while num != 1 and num not in visited:
                visited.add(num)
                num = sum(int(digit) ** 2 for digit in str(num))
            return num == 1

        curr = n + 1
        while True:
            if isHappy(curr):
                return curr
            curr += 1
