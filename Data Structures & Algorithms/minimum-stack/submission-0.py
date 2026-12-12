class MinStack:

    def __init__(self):
        self.stack = []
        self.current_min = float("inf")

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val < self.current_min:
            self.current_min = val


    def pop(self) -> None:
        popped = self.stack.pop()
        if popped == self.current_min:
            new_min = float("inf")
            for i, ele in enumerate(self.stack):
                if ele < new_min:
                    new_min = ele
            self.current_min = new_min
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.current_min
        
