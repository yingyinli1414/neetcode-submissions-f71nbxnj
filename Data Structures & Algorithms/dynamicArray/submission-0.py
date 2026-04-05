class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity=capacity
        self.lastIndex=0
        self.array=[None]*capacity

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i]=n

    def pushback(self, n: int) -> None:
        if 1+self.lastIndex<=self.capacity:
            self.array[self.lastIndex]=n
            self.lastIndex+=1
        else:
            newCapacity=2*self.capacity
            self.array=self.array+[None]*self.capacity
            print(self.array)
            self.array[self.lastIndex]=n
            self.lastIndex+=1
            self.capacity=newCapacity

    def popback(self) -> int:
        element=self.array[self.lastIndex-1]
        self.array[self.lastIndex-1]=None
        self.lastIndex=self.lastIndex-1
        return element

    def resize(self) -> None:
        newCapacity=2*self.capacity
        self.arry=self.arry+[None]*self.capacity
        self.capacity=newCapacity

    def getSize(self) -> int:
        return self.lastIndex
    
    def getCapacity(self) -> int:
        return self.capacity