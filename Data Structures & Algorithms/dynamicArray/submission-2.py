class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity=capacity
        self.ar=[0]*capacity
        self.size=0


    def get(self, i: int) -> int:
        return self.ar[i]

    def set(self, i: int, n: int) -> None:
        self.ar[i]=n

    def pushback(self, n: int) -> None:
        if self.size==self.capacity:
            print("cap full")
            self.resize()
        self.ar[self.size]=n
        self.size+=1

    def popback(self) -> int:
        self.size-=1
        
        return self.ar[self.size]

    def resize(self) -> None:
        self.ar+=[0]*self.capacity
        self.capacity*=2


    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity