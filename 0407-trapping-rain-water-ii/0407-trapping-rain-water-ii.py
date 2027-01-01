class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:
        m, n = len(heightMap), len(heightMap[0])
        heap = [] # wall's height
        visited = set()
        for i in range(m):
            for j in range(n):
                if i == 0 or i == m - 1 or j == 0 or j == n - 1:
                    heapq.heappush(heap, (heightMap[i][j], i, j))
                    visited.add((i, j))
        
        dir_ = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        water = 0
        while heap:
            h, x, y = heapq.heappop(heap)
            for ni, nj in dir_:
                nx, ny = x + ni, y + nj
                if 0 <= nx < m and 0 <= ny < n and (nx, ny) not in visited:
                    water += max(0, h - heightMap[nx][ny])
                    visited.add((nx, ny))
                    heapq.heappush(heap, (max(h, heightMap[nx][ny]), nx, ny))
        return water

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna