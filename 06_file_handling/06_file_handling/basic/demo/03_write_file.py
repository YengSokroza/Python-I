# write() is a method used to write text into a file.

# Open the file in write mode
# WARNING: "w" mode deletes the previous content before writing.
# If the file does not exist, Python creates it.
file = open("student.txt", "w")

# Write content into the file
file.write("Hello, Python Students!\n")
file.write("Welcome to File Handling.")

# \n is a newline character that moves the next text to a new line.

# Close the file after writing
file.close()