class Solution(object):
    def countComponents(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: int
        """
        res = 0
        visited = set()
        graph = defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        def bfs(i):# make this connected componects visited
            q = deque([i])
            while q:
                tmp = q.popleft()
                for n in graph[tmp]:
                    if n not in visited:
                        visited.add(n)
                        q.append(n)


        for i in range(n):
            if i not in visited:
                res += 1
                visited.add(i)
                bfs(i)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna