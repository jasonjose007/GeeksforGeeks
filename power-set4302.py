# All Subsequences of String
# Platform: GFG
# Difficulty: Medium
# Topics: Bit Magic, Strings

class Solution:
	def powerSet(self, s):
		res = []
		n = len(s)
		
		def backtrack(index, current):
			if index == n:
				res.append("".join(current))
				return
			
			# Exclude the current character
			backtrack(index + 1, current)
			
			# Include the current character
			current.append(s[index])
			backtrack(index + 1, current)
			current.pop()
			
		backtrack(0, [])
		res.sort()
		return res
