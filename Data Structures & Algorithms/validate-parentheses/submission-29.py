class Solution:
    def isValid(self, s: str) -> bool:
        opentoclose = {')': '(', '}': '{', ']': '['}
        stack = []
        for c in s:
            if c not in opentoclose:
                stack.append(c)
            else:
                if stack:
                    element = stack.pop()
                    if opentoclose[c] != element:
                        return False
                else:
                    return False
        return stack == []
        