# Pythagorean Triplet
# Platform: GFG
# Difficulty: Medium
# Topics: Arrays

class Solution:
	def pythagoreanTriplet(self, arr):
		n = len(arr)
		if n < 3:
			return False
		
		squares = set()
		for x in arr:
			squares.add(x * x)
			
		arr_sq = sorted(list(squares))
		m = len(arr_sq)
		
		for i in range(m):
			for j in range(i + 1, m):
				sum_sq = arr_sq[i] + arr_sq[j]
				if sum_sq in squares:
					return True
					
		return False