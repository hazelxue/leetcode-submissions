class Solution(object):
    def shipWithinDays(self, weights, days):
        """
        :type weights: List[int]
        :type days: int
        :rtype: int
        """
        # we cannot sort the list
        # max(weights) 3 4 5.....max?= sum(weights)
        #      F       F F T......T find first "True" using binary search

        def time(capacity):
            day = 0
            ship = 0
            for w in weights:
                ship += w
                if ship > capacity:
                    day += 1
                    ship = w
                elif ship == capacity:
                    day += 1
                    ship = 0
            if ship != 0:
                day += 1
            return day
        
        l, r = max(weights), sum(weights)
        res = 0
        while l <= r:
            mid = (l + r) // 2
            if time(mid) <= days:
                res = mid
                r = mid - 1
            else:
                l = mid + 1
        return res
                


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna