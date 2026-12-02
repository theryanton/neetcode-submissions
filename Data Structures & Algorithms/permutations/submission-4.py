class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        booleans = [False] * len(nums)
        perm = []

        def dfs():
            if len(perm) == len(nums):
                res.append(perm.copy())
                return
            
            for i in range(len(nums)):
                if not booleans[i]:
                    perm.append(nums[i])
                    booleans[i] = True
                    dfs()
                    perm.pop()
                    booleans[i] = False
        
        dfs()
        return res