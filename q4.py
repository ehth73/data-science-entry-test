def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    # Check if s is a string
    if not isinstance(s, str):
        return -1

    # Reverse the string using slicing
    return s[::-1]

    return


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"
result = string_reverse("Hello World")
print(result)
result = string_reverse("Python")
print(result)
# Additional test to return -1 if s is not a string
result = string_reverse(10)
print(result)
