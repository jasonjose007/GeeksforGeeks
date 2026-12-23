# Distinct Permutations of String
# Platform: GFG
# Difficulty: Medium
# Topics: Strings, Recursion, Backtracking

class Solution:
    def findPermutation(self, s: str) -> list[str]:
        def backtrack(path, count):
            if len(path) == len(s):
                result.append("".join(path))
                return
            
            for char in count:
                if count[char] > 0:
                    count[char] -= 1
                    path.append(char)
                    backtrack(path, count)
                    path.pop()
                    count[char] += 1

        from collections import Counter
        result = []
        count = Counter(s)
        backtrack([], count)
        return result
