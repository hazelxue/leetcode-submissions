class Solution(object):
    def findItinerary(self, tickets):
        """
        :type tickets: List[List[str]]
        :rtype: List[str]
        """
        graph = defaultdict(list)
        for frm, to in sorted(tickets):
            graph[frm].append(to)
        res = []
        def dfs(frm):
            while graph[frm]:
                nxt = graph[frm].pop(0)
                dfs(nxt)
            res.append(frm)
        dfs('JFK')
        return res[::-1]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna