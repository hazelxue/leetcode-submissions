class TrieNode(object):
    def __init__(self):
        self.children = {}
        self.word = None

class Solution(object):
    def findWords(self, board, words):
        """
        :type board: List[List[str]]
        :type words: List[str]
        :rtype: List[str]
        """
        # build trie
        root = TrieNode()
        for word in words:
            node = root
            for w in word:
                if w not in node.children:
                    node.children[w] = TrieNode()
                node = node.children[w]
            node.word = word
        
        # dfs
        m, n = len(board), len(board[0])
        dir_ = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        res = []
        def dfs(i, j, node):
            # end
            if board[i][j] not in node.children:
                return
            nxt = node.children[board[i][j]]
            if nxt.word:
                res.append(nxt.word)
                nxt.word = None
            
            # in progress
            ch = board[i][j]
            board[i][j] = '#'

            for ni, nj in dir_:
                x, y = i + ni, j + nj
                if 0 <= x < m and 0 <= y < n and board[x][y] != "#":
                    dfs(x, y, nxt)
            
            board[i][j] = ch

        # run dfs
        for i in range(m):
            for j in range(n):
                dfs(i, j, root)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna