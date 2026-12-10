class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        def search(isLeft):
            l, r = 0, len(nums) - 1
            index = -1
            while l <= r:
                mid = (l + r) // 2
                if nums[mid] == target:
                    index = mid
                    if isLeft:
                        r = mid - 1
                    else:
                        l = mid + 1
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
            return index
        
        l = search(True)
        r = search(False)
        return [l, r]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna