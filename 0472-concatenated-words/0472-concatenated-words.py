class Solution:
    def findAllConcatenatedWordsInADict(self, words: list[str]) -> list[str]:
        
        result = []
        words = set(words)
        def dfs(word, i):
            if i == len(word):
                return True
            if i in memo:
                return memo[i]
            for j in range(i + 1, len(word) + 1):
                if word[i:j] in words and dfs(word, j):
                    memo[i] = True
                    return True
            memo[i] = False
            return False

        for word in words:
            words.remove(word)
            memo = {}
            if dfs(word, 0):
                result.append(word)
            words.add(word)
        
        return result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna