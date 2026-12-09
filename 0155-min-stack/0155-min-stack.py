class MinStack:

    def __init__(self):
        self.ns=[]
        self.ms=[]

    def push(self, value: int) -> None:
        self.ns.append(value)

        if not self.ms or self.ms[-1]>=value:
            self.ms.append(value)

    def pop(self) -> None:
        if self.ns[-1]==self.ms[-1]:
            self.ns.pop()
            self.ms.pop()
        else:
            self.ns.pop()

    def top(self) -> int:
        return self.ns[-1]

    def getMin(self) -> int:
        return self.ms[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()