# Entry point for the program
# This makes sure the code only runs when this file is executed directly
if __name__ == "__main__":
    
    # Create a list of state names
    StateList = ["florida", "california", "New York", 
                 "Virginia", "texas", "alaska", "hawaii"]

    # Loop through each state in the list
    for state in StateList:
        
        # Print the current state name
        print(state)
        
        # Set total to 0 before counting character values
        tot = 0
        
        # Loop through each letter in the state name
        for each in state:
            
            # Convert the letter into its ASCII/Unicode number
            # using ord() and add it to the running total
            tot += ord(each)
        
        # Print the total value for that state's letters
        print(tot)