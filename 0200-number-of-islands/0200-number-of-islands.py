class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])
        island = 0

        def bfs(a,b):#sink island "1"->"0"
            q = deque([(a, b)])
            grid[a][b] = "0"
            dir_ = [(0, 1), (1, 0), (0, -1), (-1, 0)]
            while q:
                i, j = q.popleft()
                for nx, ny in dir_:
                    x, y = i + nx, j + ny
                    if 0 <= x < m and 0 <= y < n and grid[x][y] == "1":
                        grid[x][y] = "0"
                        q.append((x, y))

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    island += 1
                    bfs(i, j)
        return island

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna