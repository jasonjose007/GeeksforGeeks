# String Duplicates Removal
# Platform: GFG
# Difficulty: Easy
# Topics: Arrays, Strings

class Solution:
    def removeDuplicates(self, s):
        seen = set()
        result = []
        for char in s:
            if char not in seen:
                seen.add(char)
                result.append(char)
        return "".join(result)
