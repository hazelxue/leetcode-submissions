class Solution(object):
    def largestIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        dir_ = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        n = len(grid)
        area = {}

        def bfs(i, j, m):
            q = deque([(i, j)])
            grid[i][j] = m
            count = 1
            while q:
                x, y = q.popleft()
                for nx, ny in dir_:
                    ni, nj = x + nx, y + ny
                    if 0 <= ni < n and 0 <= nj < n and grid[ni][nj] == 1:
                        grid[ni][nj] = m
                        count += 1
                        q.append((ni, nj))
            area[m] = count
        
        m = 1
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    m += 1
                    bfs(i, j, m)
        
        max_area = max(area.values()) if area else 0
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 0:
                    cur_area = 1
                    visited = set()
                    for nx, ny in dir_:
                        ni, nj = i + nx, j + ny
                        if 0 <= ni < n and 0 <= nj < n and grid[ni][nj] in area and grid[ni][nj] not in visited:
                            visited.add(grid[ni][nj])
                            cur_area += area[grid[ni][nj]]
                    max_area = max(max_area, cur_area)
        return max_area

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna