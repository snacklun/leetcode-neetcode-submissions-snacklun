class MinStack:

    def __init__(self):
        # TODO: Initialize storage for (value, minimum_so_far) pairs.
        self.init_stack = []
        pass

    def push(self, val: int) -> None:
        # TODO: Empty stack: the value is its own minimum.
        # TODO: Otherwise compare val with the previous minimum.
        # TODO: Store the new pair.
        if len(self.init_stack) == 0 or val < self.init_stack[-1][1]:
            self.init_stack.append((val, val))
        else:
            self.init_stack.append((val, self.init_stack[-1][1]))
   
        pass

    def pop(self) -> None:
        if len(self.init_stack) != 0:
            self.init_stack.pop()
        pass

    def top(self) -> int:
        return self.init_stack[-1][0]

    def getMin(self) -> int:
        return self.init_stack[-1][1]
        
