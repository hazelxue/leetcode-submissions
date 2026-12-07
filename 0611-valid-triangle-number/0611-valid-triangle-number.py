class Solution(object):
    def triangleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # a + b > c
        nums.sort()
        result = 0
        for c in range(len(nums) - 1, -1, -1):#in backward order?
            a, b = 0, c - 1
            while a < b:
                sum_ = nums[a] + nums[b]
                if sum_ > nums[c]:
                    result += b - a
                    b -= 1
                else:
                    a += 1
        return result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna