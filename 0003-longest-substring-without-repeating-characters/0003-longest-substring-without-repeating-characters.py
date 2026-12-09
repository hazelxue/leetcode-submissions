class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        dic = {}#last occur index
        max_len = 0
        start = 0

        for i in range(len(s)):
            
            if s[i] in dic and dic[s[i]] >= start:
                start = dic[s[i]] + 1
            
            dic[s[i]] = i
            max_len = max(max_len, i - start + 1)

        return max_len

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna