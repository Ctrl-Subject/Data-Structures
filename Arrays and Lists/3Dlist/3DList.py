# Entry point for the program
# This makes sure the code only runs when this file is executed directly
if __name__ == "__main__":
    
    # Create a 3D list (a list containing lists, which also contain lists)
    mdList = [[[ 1,  2,  3,  4],
               [ 5,  6,  7,  8],
               [ 9, 10, 11, 12]],
              
              [[13, 14, 15, 16],
               [17, 18, 19, 20],
               [21, 22, 23, 24]]]
    
    # First loop: moves through the outer list (2 groups)
    for i in range(0, 2):
        
        # Second loop: moves through each row in each group (3 rows)
        for j in range(0, 3):
            
            # Third loop: moves through each value in the row (4 values)
            for k in range(0, 4):
                
                # Print the position (i, j, k) and the value stored there
                print("the number at point", i, j, k, "is", mdList[i][j][k])

    # Access a specific value directly using indexes
    # x = 0 (first outer list)
    # y = 1 (second row)
    # z = 2 (third number in that row)
    print("\nthe number at position, x= 0, y=1, z=2 is", mdList[0][1][2])

    # Wait for user to press Enter before closing program
    input()