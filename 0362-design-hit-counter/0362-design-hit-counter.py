class HitCounter(object):

    def __init__(self):
        # (time, hit) actually no need for hit number?
        self.q = deque()

    def hit(self, timestamp):
        """
        :type timestamp: int
        :rtype: None
        """
        self.q.append(timestamp)
        # q=[1,1,1,5,7,8]

    def getHits(self, timestamp):
        """
        :type timestamp: int
        :rtype: int
        """
        # update q, popleft old ones(>300s)
        while self.q and self.q[0] <= timestamp - 300:
            self.q.popleft()
        return len(self.q)


# Your HitCounter object will be instantiated and called as such:
# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna