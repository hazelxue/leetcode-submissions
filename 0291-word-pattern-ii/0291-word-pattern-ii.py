class Solution(object):
    def wordPatternMatch(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        ch_to_w = {}
        w_to_ch = {}
        m, n = len(pattern), len(s)

        def dfs(i, j):# can pattern[i:] and s[j:] match?
            if i == m and j == n:
                return True
            if i == m or j == n:
                return False

            # case 1: already in dict
            ch = pattern[i]
            if ch in ch_to_w:
                return s.startswith(ch_to_w[ch], j) and dfs(i + 1, j + len(ch_to_w[ch]))

            # case 2: haven't seen before
            for k in range(j + 1, n + 1): #[,)
                w = s[j:k]
                if w in w_to_ch:
                    continue
                ch_to_w[ch] = w
                w_to_ch[w] = ch
                if dfs(i + 1, k):
                    return True
                del ch_to_w[ch]
                del w_to_ch[w]
            return False
        
        return dfs(0, 0)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna