# Smallest Window Length with All
# Platform: GFG
# Difficulty: Medium
# Topics: sliding-window, Arrays, Hash, Strings

class Solution:
    def findSubString(self, s):
        if not s:
            return 0
        
        distinct_chars = set(s)
        required = len(distinct_chars)
        
        window_counts = {}
        formed = 0
        
        l = 0
        min_len = float("inf")
        
        for r in range(len(s)):
            character = s[r]
            window_counts[character] = window_counts.get(character, 0) + 1
            
            if window_counts[character] == 1:
                formed += 1
                
            while formed == required:
                if r - l + 1 < min_len:
                    min_len = r - l + 1
                    
                character = s[l]
                window_counts[character] -= 1
                if window_counts[character] == 0:
                    formed -= 1
                    
                l += 1
                
        return min_len if min_len != float("inf") else 0
