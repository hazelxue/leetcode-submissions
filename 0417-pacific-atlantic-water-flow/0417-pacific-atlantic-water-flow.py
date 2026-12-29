class Solution(object):
    def pacificAtlantic(self, heights):
        """
        :type heights: List[List[int]]
        :rtype: List[List[int]]
        """
        pacific = set()
        atlantic = set()
        m, n = len(heights), len(heights[0])
        dir_ = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        def dfs(i, j, seen):
            if (i, j) in seen:
                return
            seen.add((i, j))

            for ni, nj in dir_:
                x, y = i + ni, j + nj
                if 0 <= x < m and 0 <= y < n and heights[x][y] >= heights[i][j]:
                    dfs(x, y, seen) 
        
        for i in range(m):
            for j in range(n):
                if i == 0 or j == 0:
                    dfs(i, j, pacific)
                if i == m - 1 or j == n - 1:
                    dfs(i, j, atlantic)

        return [[i, j] for i, j in pacific & atlantic]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna