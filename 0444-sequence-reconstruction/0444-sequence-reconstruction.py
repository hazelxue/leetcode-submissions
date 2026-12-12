class Solution(object):
    def sequenceReconstruction(self, nums, sequences):
        """
        :type nums: List[int]
        :type sequences: List[List[int]]
        :rtype: bool
        """
        graph = defaultdict(list)
        pre = [0] * (len(nums) + 1)
        for s in sequences:
            for i in range(len(s) - 1):
                graph[s[i]].append(s[i + 1]) 
                pre[s[i + 1]] += 1
        q = deque([i for i in range(1, len(nums) + 1) if pre[i] == 0])
        if len(q) == 0:
            return False
        while q:
            if len(q) > 1:
                return False
            tmp = q.popleft()
            for c in graph[tmp]:
                pre[c] -= 1
                if pre[c] == 0:
                    q.append(c)
        return True

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna