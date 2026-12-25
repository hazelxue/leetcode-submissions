class Solution(object):
    def validateBinaryTreeNodes(self, n, leftChild, rightChild):
        """
        :type n: int
        :type leftChild: List[int]
        :type rightChild: List[int]
        :rtype: bool
        """
        root = None
        children = set(leftChild + rightChild)
        for i in range(n):
            if i not in children:
                root = i
        if root is None:
            return False
        
        q = deque([root])
        visited = {root}        
        while q:
            j = q.popleft()
            for x in [leftChild[j], rightChild[j]]:
                if x != -1 and x not in visited:
                    q.append(x)
                    visited.add(x)
                elif x != -1 and x in visited:
                    return False
        return len(visited) == n

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna