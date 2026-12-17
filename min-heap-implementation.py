# Min Heap Implementation
# Platform: GFG
# Difficulty: Easy
# Topics: Heap

import heapq

class MinHeap:
    
    def __init__(self):
        self.heap = []
        
    def push(self, x: int):
        heapq.heappush(self.heap, x)
        
    def pop(self):
        if self.heap:
            return heapq.heappop(self.heap)
        return -1
        
    def peek(self) -> int:
        if self.heap:
            return self.heap[0]
        return -1
        
    def size(self) -> int:
        return len(self.heap)