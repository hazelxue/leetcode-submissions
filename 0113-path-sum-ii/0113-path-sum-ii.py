# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def pathSum(self, root, targetSum):
        """
        :type root: Optional[TreeNode]
        :type targetSum: int
        :rtype: List[List[int]]
        """
        # sum, path
        path = []
        res = []

        def dfs(node, sum_):
            if not node:
                return
            
            sum_ += node.val
            path.append(node.val)
            if not node.left and not node.right and sum_ == targetSum:
                res.append(path[:])
            
            dfs(node.left, sum_)
            dfs(node.right, sum_)
            path.pop()
        
        dfs(root, 0)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna