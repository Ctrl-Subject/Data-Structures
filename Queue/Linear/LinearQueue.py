# Create Queue class
class Queue:
    
    # Constructor
    def __init__(self, size):
        
        # Create fixed-size array filled with None
        self.array = [None] * size
        
        # Head points to front of queue (where items leave)
        self.head = 0
        
        # Tail points to next empty space (where items enter)
        self.tail = 0


    # Check if queue is full
    def isFull(self):
        
        # Queue is full when tail reaches array size
        return self.tail == len(self.array)


    # Check if queue is empty
    def isEmpty(self):
        
        # Queue is empty when head and tail are equal
        return self.head == self.tail


    # Add item to queue
    def enQueue(self, data):
        
        # Stop if queue is full
        if self.isFull():
            print("Queue Full")
            return

        # Place new data at tail position
        self.array[self.tail] = data
        
        # Move tail forward
        self.tail += 1


    # Remove item from queue
    def deQueue(self):
        
        # Stop if queue is empty
        if self.isEmpty():
            print("Queue Empty")
            return None

        # Get item at front of queue
        data = self.array[self.head]
        
        # Move head forward
        self.head += 1
        
        # Return removed item
        return data


    # Print queue array
    def printQueue(self):
        print(self.array)


# Main program
if __name__ == "__main__":
    
    # Create queue with size 5
    q = Queue(5)

    # Print empty queue
    q.printQueue()

    # Add 22
    q.enQueue(22)
    q.printQueue()

    # Add 24
    q.enQueue(24)
    q.printQueue()

    # Add 29
    q.enQueue(29)
    q.printQueue()

    # Remove first item
    print(q.deQueue())

    # Add 43
    q.enQueue(43)
    q.printQueue()

    # Remove next item
    print(q.deQueue())
    q.printQueue()

    # Remove next item
    print(q.deQueue())