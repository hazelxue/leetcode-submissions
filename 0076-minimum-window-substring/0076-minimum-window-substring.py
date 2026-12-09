class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        # t in s
        need = {}#t
        for ch in t:
            need[ch] = need.get(ch, 0) + 1

        min_len = float('inf')
        start = 0
        final_start = 0
        have = {}#s
        valid = 0

        for i in range(len(s)):
            if s[i] not in need:
                continue

            have[s[i]] = have.get(s[i], 0) + 1
            if have[s[i]] == need[s[i]]:
                valid += 1
                while valid == len(need):
                    if i - start + 1 < min_len:
                        min_len = i - start + 1
                        final_start = start

                    if s[start] in need:
                        have[s[start]] -= 1
                        if have[s[start]] < need[s[start]]:
                            valid -= 1
                    start += 1
        return s[final_start: final_start + min_len] if min_len != float('inf') else ""


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna