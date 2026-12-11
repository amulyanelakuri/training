# String methods are built-in functions that help perform operations on strings.

# 1. upper() converts all letters to uppercase
text = "python"
print(text.upper())  # PYTHON

# 2. replace() replaces a specified text with another text
message = "Hello World"
print(message.replace("World", "Python"))  # Hello Python

# 3. lower() converts all letters to lowercase
print("PYTHON".lower())  # python

# 4. strip() removes whitespace from both ends
print("  Python  ".strip())  # Python

# 5. split() divides a string into a list
print("apple,banana,orange".split(","))  # ['apple', 'banana', 'orange']

# 6. find() returns the index of the first occurrence
print("Hello World".find("World"))  # 6

# 7. startswith() checks if a string starts with specified text
print("Python".startswith("Py"))  # True

# 8. endswith() checks if a string ends with specified text
print("Python".endswith("on"))  # True


