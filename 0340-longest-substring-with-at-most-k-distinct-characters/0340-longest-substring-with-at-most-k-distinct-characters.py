class Solution(object):
    def lengthOfLongestSubstringKDistinct(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        # dic: [number: times]
        start = 0
        max_len = 0
        occur = {}

        for i in range(len(s)):
            occur[s[i]] = occur.get(s[i], 0) + 1
            while len(occur) > k:
                occur[s[start]] -= 1
                if occur[s[start]] == 0:
                    del occur[s[start]]
                start += 1
            max_len = max(max_len, i - start + 1)
        return max_len

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna