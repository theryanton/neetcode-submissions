# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []

        res = []
        q = deque([root])

        while q:
            qlen = len(q)
            level = []
            for i in range(qlen):
                element = q.popleft()
                if element.left:
                    q.append(element.left)
                if element.right:
                    q.append(element.right)
                level.append(element.val)
            res.append(level)
        return res

