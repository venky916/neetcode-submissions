from collections import deque

class MyStack:

    def __init__(self):
        self.q1=deque([])
        self.q2= deque([])
        self.topp=-1
        self.length=0
        

    def push(self, x: int) -> None:
        self.q1.append(x)
        self.topp=x
        self.length+=1
        
    def pop(self) -> int:

        for _ in range(self.length-1):
            self.q2.append(self.q1.popleft())
        value = self.q1.popleft()
        self.length-=1

        if len(self.q2)>1:
            for _ in range(self.length-1):
                self.q1.append(self.q2.popleft())
        
        if len(self.q2)>0:
            newTop= self.q2.popleft()
            self.q1.append(newTop)
            self.topp= newTop

        return value
            
    def top(self) -> int:
        return self.topp
        

    def empty(self) -> bool:
        return self.length==0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()