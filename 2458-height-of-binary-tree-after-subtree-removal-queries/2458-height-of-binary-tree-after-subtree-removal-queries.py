# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def treeQueries(self, root, queries):
        """
        :type root: Optional[TreeNode]
        :type queries: List[int]
        :rtype: List[int]
        """
        # 1.height of the tree = depth + height
        # dfs
        depth = {}#node.val: depth(0, 1, 2...) use parameter, 
        # depth would not change, so we use it as index behind
        height = {}#node.val: height(...2, 1, 0) use return
        
        def dfs(node, d):
            if not node:
                return -1
            depth[node.val] = d
            h = 1 + max(dfs(node.left, d + 1), dfs(node.right, d + 1))
            height[node.val] = h
            return h
        
        # 2. keep top 2 height of tree in every depth
        dfs(root, 0)
        top2 = defaultdict(list)
        for val, d in depth.items():
            top2[d].append((height[val] + d, val))
            top2[d].sort(reverse=True)
            top2[d] = top2[d][:2]
        
        # 3.query: 1st, 2sd in top2 dict, or the only one in this depth
        res = []
        for q in queries:
            d = depth[q]
            if q != top2[d][0][1]:
                res.append(top2[d][0][0])
            else:
                if len(top2[d]) > 1:
                    res.append(top2[d][1][0])
                else:
                    res.append(d - 1)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna