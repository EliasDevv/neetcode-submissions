class Solution:
    def isValid(self, s: str) -> bool:
        valid = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        stack = []

        if not s:
            return True

        for c in s:
            if c in ('(', '{', '['):
                stack.append(c)
            elif stack:
                if stack.pop() != valid[c]:
                    return False
            else:
                return False

        return not stack
        