class Solution:
    def nthUglyNumber(self, n: int) -> int:
        # 1
        # 2 3 5
        # 4 6 10; 6 9 15; ?
        heap = [1]
        for _ in range(n - 1):
            small = heapq.heappop(heap)
            for n in [2, 3, 5]:
                if small * n not in heap:
                    heapq.heappush(heap, small * n)
        return heapq.heappop(heap)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna