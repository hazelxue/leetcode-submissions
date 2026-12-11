class Solution(object):
    def singleNonDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # 11 22 '3'3 4 55
        # 11 2'2' 33 4
        # so we are not whether mid is at the first number or the second one
        # 11 22 '3' 44 55
        # 11 2 3'3' 44 55

        l, r = 0, len(nums) - 2
        res = len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == nums[mid ^ 1]:
                l = mid + 1
            else:
                r = mid - 1
                res = mid
        return nums[res]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna