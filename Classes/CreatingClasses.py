# creates a class "blueprint" for objects to be created using
class class_name:
    
    # Constructor method
    # Runs automatically whenever an object is created
    # Used to initialise the object's attributes (variables)
    # Can take multiple parameters after "self"
    # "self" refers to the current object
    # It allows each object to store its own data
    
    def __init__(self, param_1, param_2):
        
        # Double underscore triggers name mangling
        # This makes the variable intended for internal use only
        self.__param_1 = param_1
        
        # Public attribute
        # Can be accessed directly outside the class
        self.param_2 = param_2
        
        # Attribute assigned a default value
        self.param_3 = 22
    
    
    # Getter method
    # Used to access the internal/private attribute safely
    def getParam1(self):
        return self.__param_1
    
    
    # Setter method
    # Used to update the internal/private attribute
    def setParam1(self, newValue):
        self.__param_1 = newValue

# Program entry point
# This block only runs if this file is executed directly
if __name__ == "__main__":
    
    # Create an object (instance) of the class
    MyClass = class_name(0, 35)
    
    # Call getter method to read internal attribute
    print(MyClass.getParam1())
    
    # Access and print public attribute directly
    print(MyClass.param_2)
    
    # Access and print attribute with default value
    print(MyClass.param_3)