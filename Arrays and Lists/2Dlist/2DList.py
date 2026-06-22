# Entry point for the program
# This makes sure the code only runs when this file is executed directly
if __name__ == "__main__":
    # Create a 2D list (list containing two lists)
    # First list = countries, second list = cities
    mdplaces = [["England", "Germany", "France", "scotland"],
                ["London", "Berlin", "Paris", "Edinburgh"]]

    # Start counting from 1
    point = 1

    # Loop through the outer list (there are 2 inner lists, so range is 0 to 1)
    for i in range(0, 2):
        
        # Loop through each item inside the current inner list
        for j in mdplaces[i]:
        
            # Print the position number and the current place
            print("the place at point", point, "is", j)
        
            # Increase point by 1 after each loop
            point += 1
        
    # Wait for the user to press Enter before closing the program
    input()