# read() is a method used to read all content from a file.

# Open the file in read mode
file = open("student.txt", "r")

# Read all content from the file
content = file.read()

# Display the content on the screen
print(content)

# Close the file after reading
file.close()

# Other useful reading methods:

# readline() reads only one line from the file
file.readline()

# readlines() reads all lines and returns them as a list
file.readlines()