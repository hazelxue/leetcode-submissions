# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSymmetric(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        def dfs(l, r):
            if not l and not r:
                return True
            elif not l or not r:
                return False
            elif l.val != r.val:
                return False
            
            bool1 = dfs(l.left, r.right)
            bool2 = dfs(l.right, r.left)
            return bool1 and bool2
        
        return dfs(root.left, root.right)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna