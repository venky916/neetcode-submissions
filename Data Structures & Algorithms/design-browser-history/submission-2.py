class BrowserHistory:

    def __init__(self, homepage: str):
        self.arr = [homepage]
        self.length = 1
        self.p=0

    def visit(self, url: str) -> None:
        if self.p+1 == self.length:
            self.arr.append(url)
        else:
            self.arr[self.p+1]=url

        self.p+=1
        self.length=self.p+1
        

    def back(self, steps: int) -> str:
        self.p = max(0,self.p-steps)
        return self.arr[self.p]
        
    def forward(self, steps: int) -> str:
        self.p = min(self.p+steps,self.length-1)
        return self.arr[self.p]
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)