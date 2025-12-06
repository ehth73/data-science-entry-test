def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    
    # Check if both x and y are numeric (Integer, Float)
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))) or (isinstance(x, str) or isinstance(y, str)):        
        print(-1)
        return -1
    
    
    # Swap using only x and y
    x = x + y
    y = x - y
    x = x - y

    # Print swapped values
    print("x (swapped value):", x)
    print("y (swapped value):", y)

    # Return the numbers
    return x, y


 

# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

swap("Apple", 10)
swap(9, 17)


