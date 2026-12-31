class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        current_min = min(val, self.minstack[-1] if self.minstack else val)
        self.minstack.append(current_min)

    def pop(self) -> None:
        popped_val = self.stack.pop()
        self.minstack.pop()
        return popped_val

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
