class Solution(object):
    def updateBoard(self, board, click):
        """
        :type board: List[List[str]]
        :type click: List[int]
        :rtype: List[List[str]]
        """
        i, j = click[0], click[1]
        m, n = len(board), len(board[0])
        if board[i][j] == 'M':
            board[i][j] = 'X'
            return board
        
        q = deque([(i, j)])
        board[i][j] = 'B'
        dir_ = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        while q:
            x, y = q.popleft()
            count = 0
            for nx, ny in dir_:
                ni, nj = x + nx, y + ny
                if 0 <= ni < m and 0 <= nj < n and board[ni][nj] == 'M':
                    count += 1
            
            if count > 0:
                board[x][y] = str(count)
            else:
                for nx, ny in dir_:
                    ni, nj = x + nx, y + ny
                    if 0 <= ni < m and 0 <= nj < n and board[ni][nj] == 'E':
                        board[ni][nj] = "B"
                        q.append((ni, nj))
        return board

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna