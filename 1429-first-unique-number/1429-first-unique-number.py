class FirstUnique(object):

    def __init__(self, nums):
        """
        :type nums: List[int]
        """
        self.nums = nums
        self.dict = defaultdict(int)
        for num in self.nums:
            self.dict[num] = self.dict.get(num, 0) + 1
        self.i = 0# where to check next time

    def showFirstUnique(self):
        """
        :rtype: int
        """
        while self.i < len(self.nums) and self.dict[self.nums[self.i]] > 1:
            self.i += 1
        if self.i < len(self.nums):
            return self.nums[self.i]
        return -1

    def add(self, value):
        """
        :type value: int
        :rtype: None
        """
        self.nums.append(value)
        self.dict[value] = self.dict.get(value, 0) + 1


# Your FirstUnique object will be instantiated and called as such:
# obj = FirstUnique(nums)
# param_1 = obj.showFirstUnique()
# obj.add(value)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna