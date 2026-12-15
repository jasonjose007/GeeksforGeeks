# Design MinMax Queue
# Platform: GFG
# Difficulty: Medium
# Topics: Deque, implementation, Queue

from collections import deque

class SpecialQueue:
    def __init__(self):
        self.q = deque()
        self.min_q = deque()
        self.max_q = deque()

    def enqueue(self, x):
        self.q.append(x)
        while self.min_q and self.min_q[-1] > x:
            self.min_q.pop()
        self.min_q.append(x)
        
        while self.max_q and self.max_q[-1] < x:
            self.max_q.pop()
        self.max_q.append(x)

    def dequeue(self):
        if not self.q:
            return -1
        removed = self.q.popleft()
        if self.min_q[0] == removed:
            self.min_q.popleft()
        if self.max_q[0] == removed:
            self.max_q.popleft()
        return removed

    def getFront(self):
        if not self.q:
            return -1
        return self.q[0]

    def getMin(self):
        if not self.min_q:
            return -1
        return self.min_q[0]

    def getMax(self):
        if not self.max_q:
            return -1
        return self.max_q[0]