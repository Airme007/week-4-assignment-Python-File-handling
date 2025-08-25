# File Read & Write Challenge
try:
    # Open the original file in read mode
    with open("input.txt", "r") as infile:
        content = infile.read()

    # Modify the content (example: make it uppercase)
    modified_content = content.upper()

    # Write the modified content into a new file
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print(" File has been read and modified content written to 'output.txt'")

except FileNotFoundError:
    print(" The file 'input.txt' was not found.")




    # Error Handling Lab
filename = input("Enter the filename: ")

try:
    with open(filename, "r") as file:
        print("File Content:")
        print(file.read())

except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except PermissionError:
    print(f" Error: You don’t have permission to read '{filename}'.")
except Exception as e:
    print(f" An unexpected error occurred: {e}")