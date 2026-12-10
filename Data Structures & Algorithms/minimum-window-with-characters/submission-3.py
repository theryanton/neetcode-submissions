class Solution:
    def minWindow(self, s: str, t: str) -> str:
        ccount = {}
        for c in t:
            ccount[c] = ccount.get(c, 0) + 1
        
        window = {}
        need = len(ccount)
        have = 0

        res = [0, 0]
        res_len = float('inf')

        l = 0
        for r in range(len(s)):
            window[s[r]] = window.get(s[r], 0) + 1

            if s[r] in ccount and ccount[s[r]] == window[s[r]]:
                have += 1
            
            while have == need:
                if r-l+1 < res_len:
                    res_len = r-l+1
                    res = [l, r]
                window[s[l]] -= 1
                if s[l] in ccount and window[s[l]] < ccount[s[l]]:
                    have -= 1
                l += 1
        
        l, r = res
        return s[l:r+1] if res_len != float('inf') else ""


