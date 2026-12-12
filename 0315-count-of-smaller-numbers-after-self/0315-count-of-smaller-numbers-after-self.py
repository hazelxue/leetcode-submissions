class Solution(object):
    def countSmaller(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # 5261 merge sort + record j(j num < i)
        # 25 - i
        # 16 - j
        count = [0] * len(nums)
        def merge(arr):#arr:[(val, index),...]
            if len(arr) <= 1:
                return arr

            mid = len(arr) // 2
            l = merge(arr[:mid])
            r = merge(arr[mid:])

            i = j = 0
            merged = []
            while i < len(l) and j < len(r):
                if l[i][0] <= r[j][0]:#when l=r, l go first, r could not be added into count(strictly small)
                    count[l[i][1]] += j
                    merged.append(l[i])
                    i += 1
                else:
                    merged.append(r[j])
                    j += 1
            # leftover left side
            while i < len(l):
                count[l[i][1]] += j
                merged.append(l[i])
                i += 1
            # leftover right side
            merged.extend(r[j:])#一个个加上去extend
            return merged
        
        merge([(num, i) for i, num in enumerate(nums)])
        return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna