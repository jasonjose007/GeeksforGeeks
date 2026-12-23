# Largest Permutation with Corner Insertions
# Platform: GFG
# Difficulty: Easy
# Topics: Greedy, Deque, Arrays, Algorithms

class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        from collections import deque
        n = len(arr)
        sorted_arr = sorted(arr, reverse=True)
        
        # We want to match the sorted elements to the ends (left or right).
        # To make the result lexicographically largest, we want the largest elements 
        # to appear as early as possible.
        # Let's use two pointers on sorted_arr (or just process greedily).
        # Actually, let's trace from the largest element down to the smallest.
        
        # Positions of each element in the original array
        pos = {val: i for i, val in enumerate(arr)}
        
        res = deque()
        L = 0
        R = n - 1
        
        # We can iterate through sorted order of values
        # Wait, the problem is about *where* elements are placed as we process arr from left to right.
        # But we can also think about it this way:
        # The result array is built by taking arr[i] and putting it at the left or right.
        # This means the final array will have some elements from arr placed such that
        # we process arr left to right.
        # Let's consider the elements in descending order of their values: val = n, n-1, ..., 1.
        # For a given value, its position in arr is fixed. 
        # If we insert it at the beginning, it goes to the current left. If at the end, current right.
        # To make it lexicographically largest, the largest element should ideally be at the very beginning (left).
        
        # Let's use a standard greedy approach with Deque:
        # We want the result to start with max(arr), then second max, etc.
        # Since we must process elements of arr from left to right, when we are at element x,
        # we can place it at the current left or current right of our deque.
        # To maximize lexicographically, we should place elements such that larger elements are at the left.
        # Specifically, if we process from left to right, can we just use a two-pointer approach?
        
        # Let's re-read the examples:
        # arr = [3, 1, 2, 4] -> [4, 3, 1, 2]
        # 3 inserted: [3]
        # 1 appended: [3, 1]
        # 2 appended: [3, 1, 2]
        # 4 inserted at beginning: [4, 3, 1, 2]
        
        # arr = [2, 5, 1, 7, 3] -> [7, 5, 2, 1, 3]
        # 2 inserted: [2]
        # 5 inserted at beginning: [5, 2]
        # 1 appended: [5, 2, 1]
        # 7 inserted at beginning: [7, 5, 2, 1]
        # 3 appended: [7, 5, 2, 1, 3]
        
        # Notice that elements larger than the current "leftmost" or similar?
        # Actually, if we want the result to be lexicographically largest, 
        # any element that is larger than the current left should be prepended (if it helps), 
        # but wait, we process left to right.
        # Let's maintain a window [L, R] of the result array.
        # When we process arr[i]:
        # If arr[i] is greater than the current left of our result, we should probably prepend it? 
        # Not necessarily, because we want the largest elements at the very beginning.
        # Let's sort the unique elements descending and place them.
        # Or even simpler: 
        # We can simulate the process by deciding for each element whether to put it left or right.
        # To get the lexicographically largest result:
        # If we iterate through arr from left to right:
        # If the element is greater than the current head of the result, we prepend it. Otherwise append it?
        # Let's check Example 1: arr = [3, 1, 2, 4]
        # 3: prepend -> [3]
        # 1: 1 < 3, append -> [3, 1]
        # 2: 2 < 3, append -> [3, 1, 2]
        # 4: 4 > 3, prepend -> [4, 3, 1, 2]. Matches output!
        
        # Example 2: arr = [2, 5, 1, 7, 3] -> [7, 5, 2, 1, 3]
        # 2: prepend -> [2]
        # 5: 5 > 2, prepend -> [5, 2]
        # 1: 1 < 5, append -> [5, 2, 1]
        # 7: 7 > 5, prepend -> [7, 5, 2, 1]
        # 3: 3 < 7, append -> [7, 5, 2, 1, 3]. Matches output!
        
        # Example 3: arr = [1, 2, 3, 4] -> [4, 3, 2, 1]
        # 1: prepend -> [1]
        # 2: 2 > 1, prepend -> [2, 1]
        # 3: 3 > 2, prepend -> [3, 2, 1]
        # 4: 4 > 3, prepend -> [4, 3, 2, 1]. Matches output!
        
        # Does this simple rule "if x >= res[0]: prepend else: append" always work?
        # Let's test with a counter example if any:
        # Suppose arr = [1, 3, 2]
        # 1: [1]
        # 3: 3 > 1 -> [3, 1]
        # 2: 2 < 3 -> [3, 1, 2]
        # Is [3, 1, 2] the lexicographically largest? 
        # Possible results for [1, 3, 2] with corner insertions:
        # - 1, then 3 left -> [3, 1], then 2 left -> [2, 3, 1] or right -> [3, 1, 2]
        # Between [3, 1, 2] and [3, 2, 1] (if we could do [3, 2, 1]):
        # Can we get [3, 2, 1]?
        # 1 inserted: [1]
        # 3 inserted left: [3, 1]
        # 2 inserted left? But 2 comes *after* 3 in arr. So 2 must be added after 3 is already placed.
        # Since we process left to right: arr = [1, 3, 2].
        # 1 goes to [] -> [1]
        # 3 goes to [1] -> [3, 1] (left) or [1, 3] (right)
        # 2 goes to [3, 1] -> left gives [2, 3, 1], right gives [3, 1, 2].
        # None of these give [3, 2, 1]. So [3, 1, 2] is indeed the best possible!
        
        res = deque()
        for x in arr:
            if not res:
                res.append(x)
            else:
                if x >= res[0]:
                    res.appendleft(x)
                else:
                    res.append(x)
        return list(res)
