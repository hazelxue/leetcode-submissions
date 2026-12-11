class Solution(object):
    # [1, 3, 5]
    # [1] -> 1 [2, 4] -> 3 [5, 9] -> 5
    # find first prefix >= random target(1, sum(w))
    # 为什么不带着0计算而是从1开始？忘记随机数怎么生成了

    def __init__(self, w):
        """
        :type w: List[int]
        """
        self.prefix = [w[0]]
        for weight in w[1:]:
            self.prefix.append(weight + self.prefix[-1])

    def pickIndex(self):
        """
        :rtype: int
        """
        target = random.randint(1, self.prefix[-1])
        l, r = 0, len(self.prefix) - 1
        res = 0
        while l <= r:
            mid = (l + r) // 2
            if self.prefix[mid] == target:
                return mid
            elif self.prefix[mid] > target:
                res = mid
                r = mid - 1
            else:
                l = mid + 1
        return res


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna