# Largest Subarray of Equal 0's and 1's
# Platform: GFG
# Difficulty: Medium
# Topics: sliding-window, Hash

class Solution:
    def maxLen(self, arr):
        # Replace 0 with -1 to transform the problem into finding the longest subarray with sum 0
        sum_map = {}
        max_length = 0
        current_sum = 0
        
        for i in range(len(arr)):
            current_sum += 1 if arr[i] == 1 else -1
            
            if current_sum == 0:
                max_length = i + 1
            
            if current_sum in sum_map:
                max_length = max(max_length, i - sum_map[current_sum])
            else:
                sum_map[current_sum] = i
                
        return max_length
