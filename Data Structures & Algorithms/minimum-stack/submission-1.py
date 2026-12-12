class MinStack:

    def __init__(self):
        self.array = []
        self.mini = []

    def push(self, val: int) -> None:
        self.array.append(val)
        if self.mini == [] :
            self.mini.append(val)
        elif val <= self.mini[-1]:
            self.mini.append(val)

    def pop(self) -> None:
        if self.array[-1] == self.mini[-1]:
            self.mini.pop()
        if self.array != []:
            self.array.pop()
        

    def top(self) -> int:
        if self.array != []:
            return self.array[-1]

    def getMin(self) -> int:
        return self.mini[-1]