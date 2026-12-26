class Solution(object):
    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        candidates.sort()# elements on the same level cannot be duplicate
        path = []
        res = []

        def dfs(start_index, sum_):
            if sum_ == target:
                res.append(path[:])
                return
            for i in range(start_index, len(candidates)):
                # prune
                if sum_ + candidates[i] > target:
                    break
                if i > start_index and candidates[i] == candidates[i - 1]:
                    continue
                path.append(candidates[i])
                dfs(i + 1, sum_ + candidates[i])
                path.pop()
        
        dfs(0, 0)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna