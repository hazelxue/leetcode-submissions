class Solution:
    def lengthLongestPath(self, input: str) -> int:
        lines = input.split('\n')
        depth_to_len = {-1: 0}
        max_len = 0
        for ch in lines:
            depth = ch.count('\t')
            name = ch.lstrip('\t')
            if '.' in ch:
                max_len = max(max_len, len(name) + depth_to_len[depth - 1])
            else:
                depth_to_len[depth] = depth_to_len[depth - 1] + len(name) + 1 #for '/'
        return max_len

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna