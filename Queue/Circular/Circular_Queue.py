# Circular Queue class
class CircularQueue:
    
    # Constructor
    def __init__(self, size):
        
        # Create fixed-size array
        self.array = [None] * size
        
        # Maximum queue size
        self.size = size
        
        # Front of queue (where items leave)
        self.head = 0
        
        # Next insertion position
        self.tail = 0
        
        # Number of items currently stored
        self.count = 0


    # Check if queue is empty
    def isEmpty(self):
        return self.count == 0


    # Check if queue is full
    def isFull(self):
        return self.count == self.size


    # Add new item to queue
    def enQueue(self, data):
        
        # Stop if queue is full
        if self.isFull():
            print("Queue Full")
            return

        # Insert data at tail position
        self.array[self.tail] = data
        
        # Move tail forward and wrap around if needed
        self.tail = (self.tail + 1) % self.size
        
        # Increase number of stored items
        self.count += 1


    # Remove item from queue
    def deQueue(self):
        
        # Stop if queue is empty
        if self.isEmpty():
            print("Queue Empty")
            return None

        # Get front item
        data = self.array[self.head]
        
        # Clear old position
        self.array[self.head] = None
        
        # Move head forward and wrap around if needed
        self.head = (self.head + 1) % self.size
        
        # Reduce item count
        self.count -= 1
        
        # Return removed item
        return data


    # Print current queue state
    def printQueue(self):
        print(self.array)
        print(f"head={self.head}, tail={self.tail}, count={self.count}")


# Main program
if __name__ == "__main__":

    # Create printer queue with max size 5
    printerQueue = CircularQueue(5)


    # ============================
    # Users send print jobs
    # ============================

    printerQueue.enQueue("Report.pdf")
    printerQueue.enQueue("Homework.docx")
    printerQueue.enQueue("Photo.png")

    # Show current queue
    print("Current print queue:")
    printerQueue.printQueue()


    # ============================
    # Printer processes first job
    # ============================

    # Remove first job from queue
    job = printerQueue.deQueue()

    print("\nPrinting:", job)


    # ============================
    # New jobs arrive
    # ============================

    printerQueue.enQueue("Notes.txt")
    printerQueue.enQueue("Essay.docx")

    # This causes circular wrap-around
    printerQueue.enQueue("Presentation.pptx")

    print("\nQueue after new jobs:")
    printerQueue.printQueue()


    # ============================
    # Print all remaining jobs
    # ============================

    print("\nProcessing jobs:")

    # Keep printing until queue is empty
    while not printerQueue.isEmpty():
        
        # Remove next job
        job = printerQueue.deQueue()
        
        # Print it
        print("Printed:", job)


    # Show final empty queue
    print("\nFinal queue state:")
    printerQueue.printQueue()