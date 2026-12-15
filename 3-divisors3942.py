# 3 Divisors
# Platform: GFG
# Difficulty: Medium
# Topics: Mathematics

import bisect

class Solution:
    def threeDivisors(self, queries: list[int]) -> list[int]:
        max_n = max(queries)
        limit = int(max_n**0.5) + 1
        
        is_prime = [True] * (limit + 1)
        is_prime[0] = is_prime[1] = False
        for i in range(2, int(limit**0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, limit + 1, i):
                    is_prime[j] = False
                    
        primes = [i for i, val in enumerate(is_prime) if val]
        
        squares_of_primes = [p * p for p in primes]
        squares_of_primes.sort()
        
        result = []
        for q in queries:
            count = bisect.bisect_right(squares_of_primes, q)
            result.append(count)
            
        return result
