class Solution(object):
    def minKnightMoves(self, x, y):
        """
        :type x: int
        :type y: int
        :rtype: int
        """
        q = deque([(0, 0, 0)])#(i, j, step)
        visited = {(0, 0)}
        dir_ = [(2, 1), (1, 2), (-2, 1), (-1, 2), (2, -1), (1, -2), (-2, -1), (-1, -2)]

        while q:
            i, j, step = q.popleft()
            if i == abs(x) and j == abs(y):
                return step
            for nx, ny in dir_:
                ni, nj = i + nx, j + ny
                if ni >= -2 and nj >= -2 and (ni, nj) not in visited:
                    q.append((ni, nj, step + 1))
                    visited.add((ni, nj))


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna