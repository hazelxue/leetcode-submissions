class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        # 1 | 2
        # 3 4 | 5
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        rope = (m + n + 1) // 2
        l, r = 0, m

        while l <= r:
            mid = (l + r) // 2
            rope_end = rope - mid

            left_1 = nums1[mid - 1] if mid > 0 else float('-inf')
            right_1 = nums1[mid] if mid < m else float('inf')
            left_2 = nums2[rope_end - 1] if rope_end > 0 else float('-inf')
            right_2 = nums2[rope_end] if rope_end < n else float('inf')

            if left_1 > right_2:
                r = mid - 1
            elif left_2 > right_1:
                l = mid + 1
            else:
                break
        
        if (m + n) % 2 == 1:
            return max(left_1, left_2)
        else:
            return (max(left_1, left_2) + min(right_1, right_2)) / 2.0

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna