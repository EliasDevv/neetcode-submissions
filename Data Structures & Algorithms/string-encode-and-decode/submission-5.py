class Solution:

    def encode(self, strs: List[str]) -> str:
        str_ = ""
        for s in strs:
            str_ += str(len(s)) + "#" + s
        return str_

    def decode(self, s: str) -> List[str]:
        if s == "":
            return []

        result = []
        i=0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            zahl = int(s[i:j])
            result.append(s[j+1:j+1+zahl])
            i = j+1+zahl
        return result

        