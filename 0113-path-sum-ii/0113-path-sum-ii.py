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
        if not root:
            return []
        path = [root.val]
        res = []

        def dfs(node, sum_):
            if not node:
                return
            
            sum_ += node.val
            if not node.left and not node.right and sum_ == targetSum:
                res.append(path[:])
            
            if node.left:
                path.append(node.left.val)
                dfs(node.left, sum_)
                path.pop()
            if node.right:
                path.append(node.right.val)
                dfs(node.right, sum_)
                path.pop()
        
        dfs(root, 0)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna