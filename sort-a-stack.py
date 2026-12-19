# Sort Stack
# Platform: GFG
# Difficulty: Medium
# Topics: Recursion, Stack, STL

class Solution:
    def sortStack(self, st):
        def sortedInsert(s, element):
            if not s or s[-1] < element:
                s.append(element)
                return
            temp = s.pop()
            sortedInsert(s, element)
            s.append(temp)

        if not st:
            return
        temp = st.pop()
        self.sortStack(st)
        sortedInsert(st, temp)
        return st