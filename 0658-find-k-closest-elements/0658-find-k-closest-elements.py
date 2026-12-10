class Solution(object):
    def findClosestElements(self, arr, k, x):
        """
        :type arr: List[int]
        :type k: int
        :type x: int
        :rtype: List[int]
        """
        # sliding window: if next one(out of window) is closer, throw away the left one in window
        # find the start point of the window
        l, r = 0, len(arr) - k - 1
        start = len(arr) - k

        while l <= r:
            mid = (l + r) // 2
            if x - arr[mid] <= arr[mid + k] - x:
                start = mid
                r = mid - 1
            else:
                l = mid + 1
        return arr[start:start + k]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna