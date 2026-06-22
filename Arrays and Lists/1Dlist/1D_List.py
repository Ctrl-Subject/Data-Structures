# Entry point for the program
# This makes sure the code only runs when this file is executed directly
if __name__ == "__main__":
    # Create a list of country names
    countries = ["jamaica", "germany", "france", "belgium"]

    # Start counting from 1 (instead of Python's default 0)
    count = 1

    # Loop through each country in the list
    for index in countries:
    
        # Print the position number and the country name
        print("the country at point", count, "is", index)
    
        # Increase count by 1 after each loop
        count += 1

    # Wait for the user to press Enter before closing the program
    input()