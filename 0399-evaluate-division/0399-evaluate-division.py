class Solution(object):
    def calcEquation(self, equations, values, queries):
        """
        :type equations: List[List[str]]
        :type values: List[float]
        :type queries: List[List[str]]
        :rtype: List[float]
        """
        # build graph
        graph = defaultdict(dict)
        for i, (a, b) in enumerate(equations):
            graph[a][b] = values[i]
            graph[b][a] = 1.0 / values[i]
        
        # bfs
        def bfs(a, b):
            if a not in graph or b not in graph:
                return -1.0
            q = deque([(a, 1)])
            visited = {a}
            while q:
                x, val = q.popleft()
                if x == b:
                    return val
                for y in graph[x]:
                    if y not in visited:
                        q.append((y, val * graph[x][y]))
                        visited.add(y)
            return -1.0

        # run bfs
        res = []
        for q in queries:
            res.append(bfs(q[0], q[1]))
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna