# Two Equal Sum Subarrays
# Platform: GFG
# Difficulty: Easy
# Topics: Prefix Sum, sliding-window, Arrays

class Solution:
    def canSplit(self, arr):
        total_sum = sum(arr)
        if total_sum % 2 != 0:
            return False
        
        target = total_sum // 2
        current_sum = 0
        
        for num in arr:
            current_sum += num
            if current_sum == target:
                return True
            elif current_sum > target:
                return False
                
        return False
