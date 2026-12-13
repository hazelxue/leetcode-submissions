class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):
        """
        :type beginWord: str
        :type endWord: str
        :type wordList: List[str]
        :rtype: int
        """
        wordList = set(wordList)
        q = deque([(beginWord, 1)])
        visited = {beginWord}
        while q:
            word, step = q.popleft()
            if word == endWord:
                return step
            for i in range(len(word)):
                for j in "abcdefghijklmnopqrstuvwxyz":
                    tmp = word[:i] + j + word[i + 1:]
                    if tmp in wordList and tmp not in visited:
                        q.append((tmp, step + 1))
                        visited.add(tmp)
        return 0


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna