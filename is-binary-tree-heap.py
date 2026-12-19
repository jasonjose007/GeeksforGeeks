# Is Binary Tree Heap
# Platform: GFG
# Difficulty: Medium
# Topics: Binary Search Tree, Tree, Heap

class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class Solution:
    def countNodes(self, root):
        if not root:
            return 0
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)

    def isComplete(self, root, index, total_nodes):
        if not root:
            return True
        if index >= total_nodes:
            return False
        return (self.isComplete(root.left, 2 * index + 1, total_nodes) and
                self.isComplete(root.right, 2 * index + 2, total_nodes))

    def isMaxHeap(self, root):
        if not root:
            return True
        
        if root.left:
            if root.data < root.left.data:
                return False
            if not self.isMaxHeap(root.left):
                return False
                
        if root.right:
            if root.data < root.right.data:
                return False
            if not self.isMaxHeap(root.right):
                return False
                
        return True

    def isHeap(self, root):
        if not root:
            return True
        total_nodes = self.countNodes(root)
        if not self.isComplete(root, 0, total_nodes):
            return False
        return self.isMaxHeap(root)