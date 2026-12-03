class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        substr = []

        def isPali(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True 
        
        def dfs(i):
            if i >= len(s):
                res.append(substr.copy())
                return
            
            for j in range(i, len(s)):
                if isPali(i, j):
                    substr.append(s[i:j+1])
                    dfs(j+1)
                    substr.pop()
        
        dfs(0)
        return res