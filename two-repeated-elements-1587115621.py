# Two Repeated Elements
# Platform: GFG
# Difficulty: Medium
# Topics: Arrays, Searching

class Solution:
    def twoRepeated(self, arr):
        seen = set()
        result = []
        for x in arr:
            if x in seen:
                result.append(x)
            else:
                seen.add(x)
        return result