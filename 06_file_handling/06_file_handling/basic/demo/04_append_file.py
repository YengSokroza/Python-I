# Append mode allows us to add new content to an existing file.
# Unlike "w" mode, it does not delete the previous content.

# Open the file in append mode
file = open("student.txt", "a")

# Add new content to the end of the file
file.write("\nStudent Name: John")

# Close the file
file.close()