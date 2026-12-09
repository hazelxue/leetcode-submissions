class Solution(object):
    def findContentChildren(self, g, s):
        """
        :type g: List[int] greedy children i
        :type s: List[int] cookies j
        :rtype: int
        """
        g.sort()
        s.sort()
        i, j = len(g) - 1, len(s) - 1
        children = 0
        while i >= 0 and j >= 0:
            if g[i] <= s[j]:
                children += 1
                i -= 1
                j -= 1
            else:
                i -= 1
        return children


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna