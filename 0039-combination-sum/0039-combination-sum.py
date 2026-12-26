class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        candidates.sort()
        path = []
        res = []

        def dfs(sum_, start_index):
            if sum_ == target:
                res.append(path[:])
                return
            
            for i in range(start_index, len(candidates)):
                sum_ += candidates[i]
                if sum_ > target:
                    break
                path.append(candidates[i])
                dfs(sum_, i)
                sum_ -= candidates[i]
                path.pop()
        
        dfs(0, 0)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna