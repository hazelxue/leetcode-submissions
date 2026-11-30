class TwoSum(object):

    def __init__(self):
        self.res = {}

    def add(self, number):
        """
        :type number: int
        :rtype: None
        """
        self.res[number] = self.res.get(number, 0) + 1

    def find(self, value):
        """
        :type value: int
        :rtype: bool
        """
        for num in self.res:
            target = value - num
            if target != num:
                if target in self.res:
                    return True
            else:
                if self.res[num] > 1:
                    return True
        return False


# Your TwoSum object will be instantiated and called as such:
# obj = TwoSum()
# obj.add(number)
# param_2 = obj.find(value)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna