class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        lookup = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
        }

        res = []

        def dfs(i, substr):

            if len(substr) == len(digits):
                res.append(substr)
                return
            
            possible = lookup[digits[i]]
            for letter in possible:
                dfs(i+1, substr + letter)
        if digits:
            dfs(0, "")
        return res
