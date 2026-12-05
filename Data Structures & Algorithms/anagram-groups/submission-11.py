class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sublists = {}
        for s in strs:
            sublists[str(sorted(s))] = sublists.get(str(sorted(s)), [])
            sublists[str(sorted(s))].append(s)
        return [v for v in sublists.values()]