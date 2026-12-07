class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False
        map = {
            ']': '[',
            '}': '{',
            ')': '('
        }
        stack = []
        for i in range(len(s)):
            if s[i] in map.values():
                stack.append(s[i])
            elif s[i] in map.keys() and len(stack) and map[s[i]] == stack[-1]:
                stack.pop()
            else:
                return False
        
        return len(stack) == 0