class Solution(object):
    def validTree(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: bool
        """
        # valid tree need: 
        # 1.no ring(edge = node - 1); 
        # 2.every node can be reached(bfs, visited set)

        if len(edges) != n - 1:
            return False
        
        graph = defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        visited = {0}
        q = deque([0])
        while q:
            tmp = q.popleft()
            for node in graph[tmp]:
                if node not in visited:
                    visited.add(node)
                    q.append(node)
        return len(visited) == n

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna