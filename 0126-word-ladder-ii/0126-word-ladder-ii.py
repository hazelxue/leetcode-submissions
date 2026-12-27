class Solution(object):
    def findLadders(self, beginWord, endWord, wordList):
        """
        :type beginWord: str
        :type endWord: str
        :type wordList: List[str]
        :rtype: List[List[str]]
        """
        # abc
        #  |
        # aoc
        #  |  \
        # boc - eoc
        #  |     /
        # xxx

        wordset = set(wordList)
        if endWord not in wordset:
            return []

        # bfs
        layer = {beginWord}
        wordset.discard(beginWord)
        seen = False
        parent = defaultdict(list)

        while layer and not seen:
            next_layer = set()
            for word in layer:
                for i in range(len(word)):
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        w = word[:i] + ch + word[i + 1:]
                        if w == endWord:
                            seen = True
                        if w in wordset:
                            parent[w].append(word)
                            next_layer.add(w)
            wordset -= next_layer
            layer = next_layer
        
        if not seen:
            return []
        
        # dfs
        res = []
        path = [endWord]
        def dfs(word):
            if word == beginWord:
                res.append(path[::-1])
                return
            for p in parent[word]:
                path.append(p)
                dfs(p)
                path.pop()
        
        dfs(endWord)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna