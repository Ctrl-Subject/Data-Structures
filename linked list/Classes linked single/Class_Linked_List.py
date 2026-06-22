# Create a class called node
# Each node stores data and a reference (pointer) to the next node
class node:
    
    # Constructor method
    def __init__(self, data, head=None):
        
        # Store the value inside the node
        self.data = data
        
        # Store reference to the next node
        self.head = head


# Main program starts here
if __name__ == "__main__":
    
    # Start with an empty linked list
    head = None

    # Create first node containing 40
    node1 = node(40)
    
    # Make head point to node1
    head = node1

    # Create second node containing 30
    # It points to the current head (40)
    node2 = node(30, head)
    
    # Move head to new node
    head = node2

    # Create third node containing 20
    # It points to current head (30)
    node3 = node(20, head)
    
    # Move head again
    head = node3

    # Traverse through linked list and print values
    temp = head

    # Keep moving until there are no more nodes
    while temp is not None:
        
        # Print current node data
        print(temp.data, end=" -> ")
        
        # Move to next node
        temp = temp.head

    # End of linked list
    print("None")