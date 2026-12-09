class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        i = 0
        merge = []

        while i < min(len(word1), len(word2)):
            merge.append(word1[i])
            merge.append(word2[i])
            i += 1
        if len(word1) < len(word2):
            for ch in word2[i:]:
                merge.append(ch)
        elif len(word1) > len(word2):
            for ch in word1[i:]:
                merge.append(ch)
        return "".join(merge)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna