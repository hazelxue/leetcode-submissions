class Solution:
    def trap(self, height: list[int]) -> int:
        l, r = 0, len(height) - 1
        l_max = height[l]
        r_max = height[r]
        water = 0
        while l <= r:
            if l_max < r_max:
                water += max(0, l_max - height[l])
                l += 1
                l_max = max(l_max, height[l])
            else:
                water += max(0, r_max - height[r])
                r -= 1
                r_max = max(r_max, height[r])
        return water

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna