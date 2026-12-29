class Solution:

    def encode(self, strs: List[str]) -> str:
        return ''.join([str(len(s)) + "#" + s for s in strs])

    def decode(self, s: str) -> List[str]:
        strs = []
        str_int = ""
        str_len, i = 0, 0

        while i < len(s):
            while s[i].isnumeric():
                str_int += s[i]
                i += 1
            i += 1
            str_len = int(str_int)
            strs.append(s[i:i + str_len])
            i += str_len
            str_int = ""
        return strs

