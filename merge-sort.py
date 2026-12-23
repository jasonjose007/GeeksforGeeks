# Merge Sort
# Platform: GFG
# Difficulty: Medium
# Topics: Divide and Conquer, Sorting

class Solution:
    def mergeSort(self, arr, l, r):
        if l < r:
            mid = (l + r) // 2
            self.mergeSort(arr, l, mid)
            self.mergeSort(arr, mid + 1, r)
            self.merge(arr, l, mid, r)
        return arr

    def merge(self, arr, l, mid, r):
        n1 = mid - l + 1
        n2 = r - mid

        left = arr[l:mid + 1]
        right = arr[mid + 1:r + 1]

        i = 0
        j = 0
        k = l

        while i < n1 and j < n2:
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        while i < n1:
            arr[k] = left[i]
            i += 1
            k += 1

        while j < n2:
            arr[k] = right[j]
            j += 1
            k += 1
