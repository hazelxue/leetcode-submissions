class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        nums = sorted([num, i] for i, num in enumerate(nums))
        l, r = 0, len(nums) - 1
        while l < r:
            sum_ = nums[l][0] + nums[r][0]
            if sum_ > target:
                r -= 1
            elif sum_ < target:
                l += 1
            else:
                return nums[l][1], nums[r][1]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna