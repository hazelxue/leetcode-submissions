class Solution(object):
    def possibleBipartition(self, n, dislikes):
        """
        :type n: int
        :type dislikes: List[List[int]]
        :rtype: bool
        """
        graph = defaultdict(list)
        for a, b in dislikes:
            graph[a].append(b)
            graph[b].append(a)
        
        # 1, 0
        mark = {}
        def dfs(node, color):
            if not node:
                return
            mark[node] = color
            for neibor in graph[node]:
                if neibor in mark:
                    if mark[neibor] != (1 - color):
                        return False
                else:
                    if not dfs(neibor, 1 - color):
                        return False
            return True

        for i in range(1, n + 1):
            if i not in mark:
                if not dfs(i, 0):
                    return False
        return True
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna