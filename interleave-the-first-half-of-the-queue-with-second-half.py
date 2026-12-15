# Interleave the First Half of the Queue with Second Half
# Platform: GFG
# Difficulty: Medium
# Topics: Stack, Queue, implementation

from collections import deque

class Solution:
    def rearrangeQueue(self, q):
        n = len(q)
        half = n // 2
        
        first_half = []
        for _ in range(half):
            first_half.append(q.popleft())
            
        for x in first_half:
            q.append(x)
            q.append(q.popleft())
            
        return list(q)
