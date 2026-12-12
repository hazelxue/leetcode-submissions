"""
# Definition for a Node.
class Node(object):
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution(object):
    def cloneGraph(self, node):
        """
        :type node: Node
        :rtype: Node
        """
        if not node:
            return None
        clone = {node: Node(node.val)}# also work as visited
        q = deque([node])
        while q:
            tmp = q.popleft()# the node we haven't visited
            for nb in tmp.neighbors:
                if nb not in clone:# if we haven't seen tmp's neighbor
                    clone[nb] = Node(nb.val)
                    q.append(nb)
                # build the edge with new node
                clone[tmp].neighbors.append(clone[nb])
        return clone[node]


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna