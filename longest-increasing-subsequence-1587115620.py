# Longest Increasing Subsequence
# Platform: GFG
# Difficulty: Medium
# Topics: Dynamic Programming, Binary Search

import bisect

class Solution:
    def lis(self, arr):
        if not arr:
            return 0
        
        sub = []
        for x in arr:
            idx = bisect.bisect_left(sub, x)
            if idx == len(sub):
                sub.append(x)
            else:
                sub[idx] = x
                
        return len(sub)