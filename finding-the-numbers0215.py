# Two Unique Among Pairs
# Platform: GFG
# Difficulty: Medium
# Topics: Bit Magic

class Solution:
	def singleNum(self, arr):
		xor_all = 0
		for num in arr:
			xor_all ^= num
		
		# Find the rightmost set bit
		rightmost_set_bit = xor_all & -xor_all
		
		num1 = 0
		num2 = 0
		
		for num in arr:
			if num & rightmost_set_bit:
				num1 ^= num
			else:
				num2 ^= num
				
		return sorted([num1, num2])

