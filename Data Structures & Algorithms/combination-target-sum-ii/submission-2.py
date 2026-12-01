class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []

        def dfs(i, curr, total):
            if total == target: 
                res.append(curr.copy())
            
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                if candidates[j] + total > target:
                    break
                curr.append(candidates[j])
                dfs(j+1, curr, total + candidates[j])
                curr.pop()
        
        dfs(0, [], 0)
        return res