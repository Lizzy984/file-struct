# File Read & Write Challenge

# Open the input file for reading
with open("input.txt", "r") as infile:
    content = infile.read()

# Modify the content (convert to uppercase in this example)
modified_content = content.upper()

# Write the modified content to a new file
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File has been read, modified, and saved to output.txt ✅")


# Error Handling Lab

filename = input("Enter the filename you want to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()
        print("\n--- File Content ---")
        print(content)
except FileNotFoundError:
    print(f"Error ❌: The file '{filename}' does not exist.")
except PermissionError:
    print(f"Error ❌: You don't have permission to read '{filename}'.")
except Exception as e:
    print(f"Unexpected error occurred: {e}")