class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        letter_map = [
            "",
            "",
            "abc",
            "def",
            "ghi",
            "jkl",
            "mno",
            "pqrs",
            "tuv",
            "wxyz"          
        ]

        path = []
        res = []

        def dfs(x):# x = which index is the next one(3, 4...)
            if len(path) == len(digits):
                res.append("".join(path[:]))
                return
            for i in range(len(letter_map[int(digits[x])])):
                path.append(letter_map[int(digits[x])][i])
                dfs(x + 1)
                path.pop()
        
        dfs(0)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna