class Solution(object):
    def crackSafe(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: str
        """
        seen = set()
        start = '0' * (n - 1)
        res = []

        def dfs(node):
            for i in range(k):
                word = node + str(i)
                if word not in seen:
                    seen.add(word)
                    dfs(word[1:])
                    res.append(str(i))
        
        dfs(start)
        return "".join(res) + start

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna