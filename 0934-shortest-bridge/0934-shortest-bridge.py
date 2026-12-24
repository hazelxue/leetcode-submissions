class Solution(object):
    def shortestBridge(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        q = deque()
        step = 0
        dir_ = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        m, n = len(grid), len(grid[0])
        def bfs(i, j):
            q_sink_land = deque([(i, j)])
            while q_sink_land:
                i, j = q_sink_land.popleft()
                for nx, ny in dir_:
                    x, y = i + nx, j + ny
                    if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                        grid[x][y] = 2
                        q_sink_land.append((x, y))
                        q.append((x, y))
        def find_first():
            for i in range(m):
                for j in range(n):
                    if grid[i][j] == 1:
                        grid[i][j] = 2
                        q.append((i, j))
                        bfs(i, j)
                        return
        find_first()
        
        while q:
            for i in range(len(q)):
                i, j = q.popleft()
                for nx, ny in dir_:
                    x, y = i + nx, j + ny
                    if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                        return step
                    elif 0 <= x < m and 0 <= y < n and grid[x][y] == 0:
                        grid[x][y] = 2
                        q.append((x, y))
            step += 1
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna