"""General file-handling examples using with, without try/except."""


# 1. Read data from a file and display it on the monitor (STDOUT).
with open("input.txt", "r", encoding="utf-8") as file:
	data = file.read()
print(data)


# 2. Read data from the keyboard (STDIN) and write it to a new file.
data = input("Enter text to save: ")
with open("new_file.txt", "w", encoding="utf-8") as file:
	file.write(data + "\n")


# 3. Read data from file1 and write the same data to file2.
with open("file1.txt", "r", encoding="utf-8") as source:
	data = source.read()

with open("file2.txt", "w", encoding="utf-8") as destination:
	destination.write(data)
