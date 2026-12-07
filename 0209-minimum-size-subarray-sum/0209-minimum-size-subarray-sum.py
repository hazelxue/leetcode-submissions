class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        # subarray -> sliding window
        # starts at every index, ends when >= target
        # if min(len), update
        min_len = float('inf')
        sum_ = 0
        start = 0

        for i in range(len(nums)):
            sum_ += nums[i]
            while sum_ >= target:
                min_len = min(min_len, i - start + 1)
                sum_ -= nums[start]
                start += 1

        return min_len if min_len != float('inf') else 0

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna