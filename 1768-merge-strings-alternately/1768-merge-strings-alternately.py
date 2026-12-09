class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        i = 0
        merge = []

        while i < len(word1) and i < len(word2):
            merge.append(word1[i])
            merge.append(word2[i])
            i += 1
        merge.append(word1[i:])
        merge.append(word2[i:])
        return "".join(merge)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna