# open() is a built-in Python function used to open a file.
# Syntax: open("filename", "mode")

# Common file modes:
# "r" = Read mode: Opens an existing file for reading.
# "w" = Write mode: Creates a file or overwrites existing content.
# "a" = Append mode: Adds new content to the end of a file.
# "x" = Create mode: Creates a new file, but gives an error if it already exists.

# Example: Open a file in read mode
file = open("student.txt", "r")

# close() closes the file and releases system resources.
file.close()