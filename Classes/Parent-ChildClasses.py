# this is the class found in "CreatingClasses.py"
# look in that file for explanations on creating classes
class Parent_Class:
    
    # Constructor method for parent class
    def __init__(self, param_1, param_2):
        self.__param_1 = param_1
        self.param_2 = param_2
        self.param_3 = 22
    
    
    # Getter method
    def getParam1(self):
        return self.__param_1
    
    
    # Setter method
    def setParam1(self, newValue):
        self.__param_1 = newValue


# Child class inherits all methods and attributes from Parent_Class
class Child_Class(Parent_Class):
    
    # Constructor for child class
    def __init__(self, param_1, param_2, param_4):
        
        # Calls the parent class constructor
        # This gives the child access to the parent attributes
        super().__init__(param_1, param_2)
        
        # New attribute unique to child class
        self.param_4 = param_4
    
    
    # New method only the child class has
    def displayAll(self):
        
        # Uses inherited getter method from parent class
        print(self.getParam1())
        
        # Inherited public attributes
        print(self.param_2)
        print(self.param_3)
        
        # Child's own attribute
        print(self.param_4)

# Entry point for program
if __name__ == "__main__":
    
    # Create object of child class
    MyObject = Child_Class(10, 20, 30)
    
    # Method inherited from parent class
    print(MyObject.getParam1())
    
    # Method unique to child class
    MyObject.displayAll()