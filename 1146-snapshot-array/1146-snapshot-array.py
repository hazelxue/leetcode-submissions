class SnapshotArray(object):

    def __init__(self, length):
        """
        :type length: int
        """
        self.history = [[(0, 0)] for _ in range(length)]
        self.snapshot = 0

    def set(self, index, val):
        """
        :type index: int
        :type val: int
        :rtype: None
        """
        # set(2, 3) set(2, 4) in same snapshot
        if self.history[index][-1][0] == self.snapshot:
            self.history[index][-1] = (self.snapshot, val)
        else:
            self.history[index].append((self.snapshot, val))

    def snap(self):
        """
        :rtype: int
        """
        self.snapshot += 1
        return self.snapshot - 1

    def get(self, index, snap_id):
        """
        :type index: int
        :type snap_id: int
        :rtype: int
        """
        h = self.history[index]
        l, r = 0, len(h) - 1
        res = 0
        while l <= r:
            mid = (l + r) // 2
            if h[mid][0] <= snap_id:
                res = mid
                l = mid + 1
            else:
                r = mid - 1
        return h[res][1]


# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna