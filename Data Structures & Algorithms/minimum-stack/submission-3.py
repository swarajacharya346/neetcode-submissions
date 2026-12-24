class MinStack:

    def __init__(self):
        self.st=[]
        self.curr=0

    def push(self, val: int) -> None:
        self.st.insert(len(self.st),val)
        self.curr=min(self.curr,val)

    def pop(self) -> None:
        self.st.pop()

    def top(self) -> int:
        return self.st[-1]

    def getMin(self) -> int:
        return self.curr
