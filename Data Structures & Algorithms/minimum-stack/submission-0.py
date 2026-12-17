class MinStack:        
    def __init__(self):
        self.minStack: list[tuple[int, int]] = [] 

    def push(self, val: int) -> None:
        if len(self.minStack) == 0: 
            self.minStack.append((val, val))
        else: 
            min_element = min(val, self.minStack[-1][1])
            self.minStack.append((val, min_element))

    def pop(self) -> None:
        removed_element = self.minStack.pop() 

    def top(self) -> int:
        return self.minStack[-1][0]

    def getMin(self) -> int:
        return self.minStack[-1][1]
