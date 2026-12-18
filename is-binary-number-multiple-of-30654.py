# Is Binary Number Multiple of 3
# Platform: GFG
# Difficulty: Easy
# Topics: Mathematics, Bit Magic

class Solution:
	def isMultipleOf3(self, s):
		odd_sum = 0
		even_sum = 0
		
		for i in range(len(s)):
			if s[i] == '1':
				if i % 2 == 0:
					even_sum += 1
				else:
					odd_sum += 1
					
		return 1 if (even_sum - odd_sum) % 3 == 0 else 0
