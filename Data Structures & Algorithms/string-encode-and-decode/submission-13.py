class Solution:

    def encode(self, strs: List[str]) -> str:
        strings = []
        for s in strs:
            strings.append(str(len(s)))
            strings.append('#')
            strings.append(s)
        return "".join(strings)

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = s[i:j]
            j += 1
            i = j + int(length)
            res.append(s[j:i])
        return res

