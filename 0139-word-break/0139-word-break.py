class Solution(object):
    def wordBreak(self, s, wordDict):
        """
        :type s: str
        :type wordDict: List[str]
        :rtype: bool
        """
        wordDict = set(wordDict)
        n = len(s)
        memo = {}
        def dfs(i):# can s[i:] be split
            if i == n:
                return True
            if i in memo:
                return memo[i]
            for j in range(i + 1, n + 1): #[ , )
                if s[i:j] in wordDict and dfs(j):
                    memo[i] = True
                    return True
            memo[i] = False
            return False
                    
        return dfs(0)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna