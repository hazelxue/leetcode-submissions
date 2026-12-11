class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: bool
        """
        # 22345 0122
        # throw away duplicate numbers on the left side
        l, r = 0, len(nums) - 1
        while l < r and nums[l] == nums[-1]:
            l += 1

        # 345 0122
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return True
            elif nums[mid] > nums[-1]:
                # from l to mid is increasing, we know noting about r
                # so the catgory is:
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if nums[mid] < target <= nums[r]:#decreasing
                    l = mid + 1
                else:
                    r = mid - 1
        return False


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna