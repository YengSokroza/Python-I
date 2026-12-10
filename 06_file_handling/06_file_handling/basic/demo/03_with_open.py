# with open() is a recommended way to work with files.
# It automatically closes the file after the operation is completed.
# We do not need to call file.close() manually.

# Example: Reading a file
with open("student.txt", "r") as file:

    # Read all content from the file
    content = file.read()

    # Display the content
    print(content)


# Example: Writing to a file
with open("student.txt", "w") as file:

    # Write content into the file
    file.write("Learning Python File Handling!")

# The file is automatically closed when the with block ends.