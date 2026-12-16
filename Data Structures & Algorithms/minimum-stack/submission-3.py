class MinStack:

    def __init__(self):
        self.arr = []
        self.mins = []


    def push(self, val: int) -> None:
        self.arr.append(val)
        if len(self.mins) == 0 or val <= self.mins[-1]:
            self.mins.append(val)

    def pop(self) -> None:
        candidate = self.arr.pop()
        # use the property that the popped value, if it impacts
        # the min, will be the most recent value in mins
        if candidate == self.mins[-1]:
            self.mins.pop()
        
        


    def top(self) -> int:
        return self.arr[-1]

    def getMin(self) -> int:
        return self.mins[-1]