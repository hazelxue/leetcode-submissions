class Solution(object):
    def findMin(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        l, r = 0, len(nums) - 1
        while l < r and nums[l] == nums[r]:# throw away duplicate number on the left
            l += 1

        index = l #anything
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] <= nums[-1]:# on the right side
                index = mid
                r = mid - 1
            else:
                l = mid + 1
        return nums[index]


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna