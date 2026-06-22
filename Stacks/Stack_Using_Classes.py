class stack:
    def __init__(self, Size):
        self.__List = [None] * Size
        self.HeadPointer = 0

    def isFull(self):
        return self.HeadPointer == len(self.__List)

    def isEmpty(self):
        return self.HeadPointer == 0

    def pop(self):
        if self.isEmpty():
            print("Stack Is Empty")
            return -1

        self.HeadPointer -= 1
        temp = self.__List[self.HeadPointer]
        self.__List[self.HeadPointer] = None
        return temp

    def push(self, data):
        if self.isFull():
            print("Stack Overflow")
            return -1

        self.__List[self.HeadPointer] = data
        self.HeadPointer += 1
        return 0

    def printStack(self):
        print(self.__List)


if __name__ == "__main__":
    Names = stack(5)

    Names.push("Alice")
    Names.push("Bob")

    Names.printStack()

    print(Names.pop())

    Names.printStack()