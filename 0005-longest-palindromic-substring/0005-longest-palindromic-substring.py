class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        if len(s) == 1:
            return s
        def is_palindromic(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return l + 1, r - 1
        
        max_len = 0
        start = 0
        for i in range(len(s)):
            # abcba
            l, r = is_palindromic(i, i)
            if r - l + 1 > max_len:
                start = l
                max_len = r - l + 1
            # abba
            if i + 1 < len(s):
                l, r = is_palindromic(i, i + 1)
                if r - l + 1 > max_len:
                    start = l
                    max_len = r - l + 1
        return s[start: start + max_len]



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna