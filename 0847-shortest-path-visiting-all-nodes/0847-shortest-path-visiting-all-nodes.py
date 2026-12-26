class Solution(object):
    def shortestPathLength(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: int
        """
        q = deque()
        visited = set()
        n = len(graph)

        for i in range(n):
            state = (i, frozenset([i]))
            visited.add(state)
            q.append(state)
        
        step = 0
        while q:
            for i in range(len(q)):
                node, seen = q.popleft()
                if len(seen) == n:
                    return step
                for j in graph[node]:
                    state = (j, seen | {j})
                    if state not in visited:
                        visited.add(state)
                        q.append(state)
            step += 1


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna