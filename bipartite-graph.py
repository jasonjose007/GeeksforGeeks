# Bipartite Graph
# Platform: GFG
# Difficulty: Medium
# Topics: DFS, Graph, BFS

class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        from collections import deque
        
        V = len(adj)
        color = [-1] * V
        
        for i in range(V):
            if color[i] == -1:
                queue = deque([i])
                color[i] = 0
                
                while queue:
                    u = queue.popleft()
                    
                    for v in adj[u]:
                        if color[v] == -1:
                            color[v] = 1 - color[u]
                            queue.append(v)
                        elif color[v] == color[u]:
                            return False
                            
        return True
