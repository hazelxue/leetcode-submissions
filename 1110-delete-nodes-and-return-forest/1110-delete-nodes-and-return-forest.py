# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def delNodes(self, root, to_delete):
        """
        :type root: TreeNode
        :type to_delete: List[int]
        :rtype: List[TreeNode]
        """
        # 1. cut the edge(children return None to its parent) -> recursive order: left, right, middle
        # 2. add new root to res

        res = []
        to_delete = set(to_delete)

        def dfs(node):
            if not node:
                return
            # l, r
            node.left = dfs(node.left)
            node.right = dfs(node.right)
            # mid
            if node.val in to_delete:
                if node.left:
                    res.append(node.left)
                if node.right:
                    res.append(node.right)
                return None    # if delete it, return None to its parent
            return node        #if not delete, return itself

        if dfs(root):# check if root return something(haven't been deleted)
            res.append(root)
        return res
                

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna