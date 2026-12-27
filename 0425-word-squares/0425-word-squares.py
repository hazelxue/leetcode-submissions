class Solution(object):
    def wordSquares(self, words):
        """
        :type words: List[str]
        :rtype: List[List[str]]
        """
        # b a l l
        # a r e a
        # l e a d
        # l a d y
        prefix_dic = defaultdict(list)
        for w in words:
            for i in range(len(w)):# i = 0,1,2,3 "" "b" "ba" "bal"
                prefix_dic[w[:i]].append(w)

        res = []
        path = []
        def dfs():
            if len(path) == len(words[0]):
                res.append(path[:])
                return
            n = len(path)
            prefix = "".join(p[n] for p in path)
            for w in prefix_dic[prefix]:
                path.append(w)
                dfs()
                path.pop()
        
        dfs()
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna