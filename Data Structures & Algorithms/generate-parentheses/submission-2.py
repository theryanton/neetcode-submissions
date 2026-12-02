class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(open, close, par):
            if open == close == n:
                res.append(''.join(par))
                return
            
            if open < n:
                par.append('(')
                dfs(open + 1, close, par)
                par.pop()
            if close < open:
                par.append(')')
                dfs(open, close + 1, par)
                par.pop()

        dfs(0, 0, [])
        return res