class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        def hour(speed):
            res = 0
            for p in piles:
                res += (p + speed - 1) // speed#round up
            return res
        
        # 1 2 3 4 5 6
        # F F F T T T find first "True" using binary search
        l, r = 1, max(piles)
        res = 0
        while l <= r:
            mid = (l + r) // 2
            if hour(mid) <= h:
                res = mid
                r = mid - 1
            else:
                l = mid + 1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna