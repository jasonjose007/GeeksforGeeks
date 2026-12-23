# Check Triplet With 0 Sum
# Platform: GFG
# Difficulty: Medium
# Topics: two-pointer-algorithm, Arrays, Searching, Hash, Sorting

class Solution:
    def findTriplets(self, arr: list[int]) -> bool:
        arr.sort()
        n = len(arr)
        for i in range(n - 2):
            if i > 0 and arr[i] == arr[i - 1]:
                continue
            left = i + 1
            right = n - 1
            while left < right:
                current_sum = arr[i] + arr[left] + arr[right]
                if current_sum == 0:
                    return True
                elif current_sum < 0:
                    left += 1
                else:
                    right -= 1
        return False