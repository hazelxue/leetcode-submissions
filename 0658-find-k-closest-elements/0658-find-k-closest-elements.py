class Solution(object):
    def findClosestElements(self, arr, k, x):
        """
        :type arr: List[int]
        :type k: int
        :type x: int
        :rtype: List[int]
        """
        # sliding window: if next one(out of window) is closer, throw away the left one in window
        window = deque()
        for i in range(k):
            window.append(arr[i])
        for i in range(k, len(arr)):
            if arr[i] - x < x - window[0]:
                window.popleft()
                window.append(arr[i])
        return list(window)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna