class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return "%000%"

        s = ""
        for i in range(len(strs)):
            s += strs[i]
            if i < len(strs) - 1:
                s += "%$%"

        return s

    def decode(self, s: str) -> List[str]:
        if s == "%000%":
            return []

        return s.split("%$%")