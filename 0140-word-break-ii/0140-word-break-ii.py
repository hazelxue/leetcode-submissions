class Solution(object):
    def wordBreak(self, s, wordDict):
        """
        :type s: str
        :type wordDict: List[str]
        :rtype: List[str]
        """
        wordset = set(wordDict)
        memo = {}
        n = len(s)

        def dfs(i):
            if i == n:
                return [""]
            if i in memo:
                return memo[i]
            res = []
            for j in range(i + 1, n + 1):
                if s[i:j] in wordset:
                    for ws in dfs(j):
                        res.append(s[i:j] + " " + ws if ws else s[i:j])
            memo[i] = res
            return res
        
        return dfs(0)


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna