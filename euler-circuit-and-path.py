# Euler Circuit and Path
# Platform: GFG
# Difficulty: Medium
# Topics: Graph

class Solution:
	def isEulerCircuit(self, adj):
		V = len(adj)
		
		# Helper function to check if all vertices with non-zero degree are connected
		def isConnected():
			non_zero_vertex = -1
			for i in range(V):
				if len(adj[i]) > 0:
					non_zero_vertex = i
					break
			
			if non_zero_vertex == -1:
				return True
				
			visited = [False] * V
			queue = [non_zero_vertex]
			visited[non_zero_vertex] = True
			
			while queue:
				u = queue.pop(0)
				for v in adj[u]:
					if not visited[v]:
						visited[v] = True
						queue.append(v)
						
			for i in range(V):
				if not visited[i] and len(adj[i]) > 0:
					return False
			return True

		if not isConnected():
			return 0
			
		odd_degree_count = 0
		for i in range(V):
			if len(adj[i]) % 2 != 0:
				odd_degree_count += 1
				
		if odd_degree_count == 0:
			return 2
		elif odd_degree_count == 2:
			return 1
		else:
			return 0