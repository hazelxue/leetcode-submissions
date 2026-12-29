class Solution(object):
    def removeStones(self, stones):
        """
        :type stones: List[List[int]]
        :rtype: int
        """
        graph = defaultdict(list)
        for i, j in stones:
            for a, b in stones:
                if i == a or j == b:
                    graph[(i, j)].append((a, b))
        
        visited = set()
        def dfs(i, j):
            visited.add((i, j))
            for a, b in graph[(i, j)]:
                if (a, b) not in visited:
                    dfs(a, b)
        
        res = 0
        for i, j in stones:
            if (i, j) not in visited:
                dfs(i, j)
                res += 1
        return len(stones) - res


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna