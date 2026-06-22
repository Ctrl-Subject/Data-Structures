#=================================
#=        Hashing Stuff          =
#=================================

# Create a 2D list (6 tables, each with 30 spaces)
# All values start as None (empty)
HashList = [[None] * 30, [None] * 30, [None] * 30,
            [None] * 30, [None] * 30, [None] * 30]


# Hash function:
# Converts a string into a number by adding the ASCII/Unicode
# value of every character, then reducing it with modulo 5
def hashFunc(item) -> int:
    tot = 0
    
    # Loop through each character in the string
    for character in item:
        
        # Convert character to number and add to total
        tot += ord(character)

    # Reduce total to a number between 0 and 4
    tot = tot % 5
    
    # Return hash value
    return tot


# Adds an item into the hash table
def addToTable(item):
    
    # Get hash value for item
    val = hashFunc(item)

    # Search through each table (vertical collision handling)
    for i in range(0, len(HashList)):
        
        # If slot is empty, store item there
        if HashList[i][val] == None:
            HashList[i][val] = item
            
            # Stop once inserted
            break


# Find where an item is stored
def locFromTable(item):
    
    # Get hash value
    val = hashFunc(item)

    # Check first table
    if HashList[0][val] == item:
        return print("0:" + str(val), item)

    # Otherwise assume second table
    else:
        return print("1:" + str(val), item)


# Print the entire hash table neatly
def printTable():
    
    # Number of tables (6)
    num_tables = len(HashList)

    # Number of rows in each table (30)
    num_rows = len(HashList[0])

    # Build column headers
    headers = []

    for table_num in range(num_tables):
        headers.extend([f"Index {table_num}", f"Value {table_num}"])

    # Store table rows
    rows = []

    # Loop through each row position
    for row in range(num_rows):
        current_row = []

        # Check each table
        for table_num in range(num_tables):
            
            # Get stored value
            value = HashList[table_num][row]

            # Add index and stored value
            current_row.extend([
                f"{table_num}:{row}",
                "" if value is None else str(value)
            ])

        rows.append(current_row)

    # Combine everything for width calculations
    all_rows = [headers] + rows

    # Find longest item in each column
    col_widths = []

    for col in range(len(headers)):
        max_width = max(len(str(r[col])) for r in all_rows)
        col_widths.append(max_width)

    # Build border line
    border = "+"
    for width in col_widths:
        border += "-" * (width + 2) + "+"

    # Print top border
    print(border)

    # Print headers
    header_row = "|"
    for i, header in enumerate(headers):
        header_row += " " + header.ljust(col_widths[i]) + " |"

    print(header_row)
    print(border)

    # Print each row of table
    for row in rows:
        row_text = "|"

        for i, value in enumerate(row):
            row_text += " " + str(value).ljust(col_widths[i]) + " |"

        print(row_text)

    # Print bottom border
    print(border)


#=================================
#=             Main              =
#=================================

if __name__ == "__main__":
    
    # Add values to hash table
    # Some duplicates are inserted intentionally
    addToTable("Florida")
    addToTable("Alaska")
    addToTable("Alaskaa")

    addToTable("Florida")
    addToTable("Alaska")
    addToTable("Alaskaa")

    addToTable("Florida")
    addToTable("Alaska")
    addToTable("Alaskaa")

    addToTable("Florida")
    addToTable("Alaska")
    addToTable("Alaskaa")

    # Print the completed table
    printTable()