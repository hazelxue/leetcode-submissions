class Solution(object):
    def numBusesToDestination(self, routes, source, target):
        """
        :type routes: List[List[int]]
        :type source: int
        :type target: int
        :rtype: int
        """
        # build graph: station:[route1, route2,...]
        graph = defaultdict(list)
        for i, route in enumerate(routes):
            for r in route:
                graph[r].append(i)
        
        # bfs
        q = deque([source])
        step = 0
        visited_station = {source}
        visited_route = set()
        while q:
            for i in range(len(q)):
                s = q.popleft()
                if s == target:
                    return step
                for x in graph[s]:
                    if x not in visited_route:
                        visited_route.add(x)
                        for y in routes[x]:
                            if y not in visited_station:
                                visited_station.add(y)
                                q.append(y)
            step += 1
        return -1

            


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna