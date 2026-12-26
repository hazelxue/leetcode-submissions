class Solution(object):
    def maximumDetonation(self, bombs):
        """
        :type bombs: List[List[int]]
        :rtype: int
        """
        # buld the graph
        graph = defaultdict(list)
        for i in range(len(bombs)):
            for j in range(len(bombs)):
                if i != j and (bombs[i][0] - bombs[j][0]) ** 2 + (bombs[i][1] - bombs[j][1]) ** 2 <= (bombs[i][2]) ** 2:
                    graph[i].append(j)
        
        # run bfs
        max_bomb = 0
        def bfs(i):
            q = deque([i])
            cur_bomb = 1
            visited = {i}
            while q:
                x = q.popleft()
                if x in graph:
                    for j in graph[x]:
                        if j not in visited:
                            q.append(j)
                            cur_bomb += 1
                            visited.add(j)
            return cur_bomb
        
        for i in range(len(bombs)):
            max_bomb = max(bfs(i), max_bomb)
        return max_bomb

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna