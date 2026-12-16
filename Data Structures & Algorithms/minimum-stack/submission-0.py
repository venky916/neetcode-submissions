class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack=[]
        

    def push(self, val: int) -> None:
        self.stack.append(val)

        if not self.minStack:
            self.minStack.append((val,len(self.stack)-1))
        else:
            if self.minStack[-1][0] > val:
                self.minStack.append((val,len(self.stack)-1))


    def pop(self) -> None:
        currentIndex = len(self.stack)-1
        value = self.stack.pop()

        if value == self.minStack[-1][0] and currentIndex == self.minStack[-1][1]:
            self.minStack.pop()

        
    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minStack[-1][0]
        
