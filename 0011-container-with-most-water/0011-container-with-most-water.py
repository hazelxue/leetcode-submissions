class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        rain = 0
        l, r = 0, len(height) - 1
        lh, rh = height[l], height[r]

        while l < r:
            h = min(lh, rh)
            rain = max(rain, (r - l) * h)
            if lh < rh:
                l += 1
                lh = height[l]
            else:
                r -= 1
                rh = height[r]
        return rain

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna