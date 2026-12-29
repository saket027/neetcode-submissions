class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = { ")": "(", "}": "{", "]": "["}
        for symbol in s:
            if symbol not in closeToOpen:
                stack.append(symbol)
            else:
                if not stack:
                    return False
                elif stack.pop() != closeToOpen[symbol]:
                    return False
        return len(stack) == 0
