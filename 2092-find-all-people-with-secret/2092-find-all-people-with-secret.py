class Solution:
    def findAllPeople(self, n: int, meetings: list[list[int]], firstPerson: int) -> list[int]:
        meetings.sort(key = lambda x: x[2])
        time_to_meeting = defaultdict(list)
        for i, j, t in meetings:
            time_to_meeting[t].append((i, j, t))
        
        visited = {0, firstPerson}
        def dfs(time, graph):
            q = deque([x for x in graph if x in visited])
            while q:
                x = q.popleft()
                for y in graph[x]:
                    if y not in visited:
                        visited.add(y)
                        q.append(y)                           

         
        for t, meets in time_to_meeting.items():
            graph = defaultdict(list) 
            for i, j, t in meets:
                graph[i].append(j)
                graph[j].append(i)
            dfs(t, graph)
        
        return [x for x in visited]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna