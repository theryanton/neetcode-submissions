class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        ccount = {}
        maxfreq = 0
        maxlen = 0
        for r in range(len(s)):
            ccount[s[r]] = ccount.get(s[r], 0) + 1
            maxfreq = max(maxfreq, ccount[s[r]])

            while (r - l + 1) - maxfreq > k:
                ccount[s[l]] -= 1
                l += 1
            maxlen = max(r-l+1, maxlen)
        return maxlen

