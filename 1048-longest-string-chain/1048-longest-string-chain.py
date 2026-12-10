class Solution(object):
    def longestStrChain(self, words):
        """
        :type words: List[str]
        :rtype: int
        """

        # "ba" has 2 predecessor, "bca" = "ba" + 1 -> dp problem
        words = sorted(words, key=len)
        dp = {}
        max_ = 1

        for i in range(len(words)):
            cur = 1
            for j in range(len(words[i])):
                tmp = words[i][:j] + words[i][j + 1:]
                if tmp in dp:
                    cur = max(cur, dp[tmp] + 1)
            dp[words[i]] = cur
            max_ = max(max_, dp[words[i]])

        return max_


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna